"""Train a logistic-regression prototype; no executable data or network access.
Requires scikit-learn only on the training workstation, not in deployed inference.
GPL-3.0-only.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import random
import sys
import zlib

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, roc_auc_score, average_precision_score
from sklearn.preprocessing import StandardScaler

from shared.ai import FEATURES, FEATURE_SCHEMA, AI_LIMIT, MIN_BYTES, ProfileModel, features_from_counts, count_bytes


def synthetic(seed, amount):
    """Two deliberately artificial classes. Both contain only harmless bytes.
    Class 0 = structured character/repetition mixtures; class 1 = noise-like
    mixture, including compressed harmless text. Not security ground truth.
    """
    rng = random.Random(seed)
    rows, labels = [], []
    for i in range(amount):
        label = i % 2
        n = rng.randrange(512,8192)
        # Multiple harmless patterns, including zero padding, repeated binary,
        # varied alphabets and plain text, so the model need not infer risk
        # from a single kind of synthetic text.
        mode = rng.randrange(5)
        if mode==0: alphabet = [0]
        elif mode==1: alphabet = [rng.randrange(256)]
        elif mode==2: alphabet = rng.sample(range(256),rng.choice((4,8,16,32)))
        elif mode==3: alphabet = list(b"ordinary harmless words 12345\n")
        else: alphabet = list(range(32,127))
        structured = rng.choices(alphabet,k=n)
        # Some overlap makes the pipeline less trivial; never malware.
        ratio = rng.uniform(.0,.40) if label==0 else rng.uniform(.55,1)
        k = int(n*ratio)
        if label and i % 7 == 1:
            source = bytes(rng.choices(range(256), k=n))
            data = zlib.compress(source)
        else:
            for j in rng.sample(range(n), k):
                structured[j] = rng.randrange(256)
            data = bytes(structured)
        rows.append(features_from_counts(count_bytes(data)))
        labels.append(label)
    return np.array(rows),np.array(labels)


def research_rows(paths, max_rows):
    """Load explicitly selected curated raw histogram JSONL. Reject duplicates.
    Required: sha256, label (0/1), histogram (256 integer counts). A curated
    file must contain only one declared file type; no raw executables accepted.
    """
    rows,labels,seen = [],[],set()
    for path in paths:
        with path.open("rb") as f:
            while True:
                line = f.readline(4*1024*1024+1)
                if not line: break
                if len(line)>4*1024*1024: raise ValueError("JSONL row >4 MiB")
                if not line.strip(): continue
                obj = json.loads(line)
                sha = obj.get("sha256")
                if not isinstance(sha,str) or len(sha)!=64 or any(c not in "0123456789abcdef" for c in sha):
                    raise ValueError("invalid sample identity")
                label = obj.get("label")
                if type(label) is not int or label not in (0,1):
                    raise ValueError("invalid binary label")
                if sha in seen: raise ValueError("duplicate sample")
                counts = obj.get("histogram")
                if not isinstance(counts,list) or len(counts)!=256 or any(type(c) is not int or c<0 for c in counts):
                    raise ValueError("invalid histogram")
                n = sum(counts)
                if not MIN_BYTES <= n <= AI_LIMIT: continue
                seen.add(sha)
                rows.append(features_from_counts(counts)); labels.append(label)
                if len(rows)>max_rows: raise ValueError("row cap reached; curate input before training")
    if len(set(labels))!=2 or len(rows)<100: raise ValueError("need both labels and >=100 accepted rows")
    return np.array(rows),np.array(labels),seen


def fit(train_x,train_y,test_x,test_y,task,model_id):
    scale=StandardScaler().fit(train_x)
    clf=LogisticRegression(max_iter=1000,random_state=42).fit(scale.transform(train_x),train_y)
    # Fold scaling into coefficients for a small and safe portable JSON model.
    w=clf.coef_[0]/scale.scale_
    b=float(clf.intercept_[0]-np.dot(w,scale.mean_))
    doc={"format":"paker-logistic-v1","feature_schema":FEATURE_SCHEMA,"features":list(FEATURES),
         "model_id":model_id,"task":task,"weights":w.tolist(),"bias":b,
         "validated_for_malware":False}
    data=(json.dumps(doc,ensure_ascii=True,sort_keys=True,indent=2,allow_nan=False)+"\n").encode()
    scores=clf.predict_proba(scale.transform(test_x))[:,1]
    exported=ProfileModel.from_bytes(data,hashlib.sha256(data).hexdigest())
    portable=np.array([exported.predict(row) for row in test_x])
    max_delta=float(np.max(np.abs(scores-portable)))
    if max_delta>1e-9: raise ValueError("portable inference differs from training runtime")
    pred=(scores>=.5).astype(int)
    tn,fp,fn,tp=map(int,confusion_matrix(test_y,pred,labels=[0,1]).ravel())
    report={"task":task,"train_rows":len(train_y),"test_rows":len(test_y),"threshold_for_research_only":.5,
            "roc_auc":float(roc_auc_score(test_y,scores)),
            "average_precision":float(average_precision_score(test_y,scores)),
            "confusion_matrix":{"tn":tn,"fp":fp,"fn":fn,"tp":tp},
            "fpr":fp/(fp+tn),"tpr":tp/(tp+fn),
            "model_sha256":hashlib.sha256(data).hexdigest(),"portable_max_abs_delta":max_delta,
            "validated_for_malware":False,
            "note":"Synthetic profile results are NOT malware detection metrics." if task=="synthetic-profile"
                   else "Research metric on supplied data; not a validated production detector."}
    return data,report


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--metrics",type=Path,required=True)
    parser.add_argument("--train",type=Path,nargs="+")
    parser.add_argument("--test",type=Path,nargs="+")
    parser.add_argument("--model-id",default="paker-profile-demo-v1")
    parser.add_argument("--dataset-note",help="Required for research: source, license, split and file type")
    args=parser.parse_args()
    if args.out.exists() or args.metrics.exists(): parser.error("output must be a new file")
    if args.train or args.test:
        if not args.train or not args.test or not args.dataset_note:
            parser.error("separate train/test and dataset provenance required")
        if not args.model_id.startswith("paker-research-"): parser.error("research model id must start paker-research-")
        x,y,train_ids=research_rows(args.train,200_000)
        xt,yt,test_ids=research_rows(args.test,100_000)
        if train_ids&test_ids: parser.error("train/test overlap")
        task="malware-research"
    else:
        if args.model_id!="paker-profile-demo-v1": parser.error("fixed demo model identity")
        x,y=synthetic(4321,1200); xt,yt=synthetic(9123,400); task="synthetic-profile"
    data,metrics=fit(x,y,xt,yt,task,args.model_id)
    if args.dataset_note: metrics["dataset_note"]=args.dataset_note
    with args.out.open("xb") as f: f.write(data)
    with args.metrics.open("x",encoding="utf-8") as f: json.dump(metrics,f,indent=2)
    print(json.dumps(metrics,indent=2))

if __name__=="__main__": main()
