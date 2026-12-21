"""Train on the official UCI PhiUSIIL archive, without accessing any URL.
GPL-3.0-only. Only URL and label columns used; raw data stays outside project.
"""
from __future__ import annotations
import argparse, csv, hashlib, io, json, math, sys, zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import roc_auc_score, average_precision_score
from shared.url_ai import parse_url, FEATURES, SCHEMA, UrlModel

def digest(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def partition(domain):
    return int.from_bytes(hashlib.sha256(("paker-url-v1:"+domain).encode()).digest()[:8],"big")%100
def read_rows(path):
    rows={}; conflicted=set(); malformed=0; duplicates=0; total=0
    with zipfile.ZipFile(path) as z:
        entries=[i for i in z.infolist() if i.filename=="PhiUSIIL_Phishing_URL_Dataset.csv"]
        if len(entries)!=1 or entries[0].file_size>100_000_000: raise ValueError("unexpected archive")
        with io.TextIOWrapper(z.open(entries[0]),encoding="utf-8-sig",newline="") as f:
            reader=csv.DictReader(f)
            if not {"URL","label"}<=set(reader.fieldnames or []): raise ValueError("missing columns")
            for row in reader:
                total+=1
                if total>250000: raise ValueError("too many rows")
                if row["label"] not in ("0","1"): raise ValueError("unknown label")
                try: p=parse_url(row["URL"])
                except ValueError: malformed+=1; continue
                y=int(row["label"]=="0")
                key=hashlib.sha256(p.canonical.encode()).digest()
                if key in conflicted: duplicates+=1; continue
                if key in rows:
                    duplicates+=1
                    if rows[key][0]!=y: del rows[key]; conflicted.add(key)
                    continue
                rows[key]=(y,p.domain,p.features)
    return rows,{"raw_rows":total,"invalid_or_unsupported":malformed,
                 "duplicates":duplicates,"conflicting_unique_urls":len(conflicted),"used":len(rows)}
def metrics(y,s,t):
    y=np.asarray(y,dtype=bool); a=s>=t
    tp=int(np.sum(a&y)); fp=int(np.sum(a&~y)); tn=int(np.sum(~a&~y)); fn=int(np.sum(~a&y))
    return {"threshold":float(t),"tp":tp,"fp":fp,"tn":tn,"fn":fn,
            "recall":tp/max(1,tp+fn),"fpr":fp/max(1,fp+tn),"precision":tp/max(1,tp+fp),
            "accuracy":(tp+tn)/len(y)}
def choose_threshold(y,s,target):
    neg=np.sort(s[np.asarray(y)==0]); allowed=int(len(neg)*target)
    return float(np.nextafter(neg[-allowed-1],1.0))
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("archive",type=Path); ap.add_argument("--expected-sha256",required=True)
    ap.add_argument("--model",type=Path,required=True); ap.add_argument("--metrics",type=Path,required=True)
    a=ap.parse_args()
    sha=digest(a.archive)
    if sha!=a.expected_sha256: raise SystemExit("dataset digest mismatch")
    rows,summary=read_rows(a.archive)
    x=[]; y=[]; groups=[]; parts=[]
    for label,domain,features in rows.values():
        x.append(features); y.append(label); groups.append(domain); parts.append(partition(domain))
    x=np.array(x); y=np.array(y); parts=np.array(parts)
    masks=[parts<70,(parts>=70)&(parts<85),parts>=85]
    train,val,test=masks
    if any(len(set(y[m]))!=2 for m in masks): raise SystemExit("missing class")
    # Earlier full-URL model exploited collection-format differences
    # (www, trailing slash, scheme and path). Use hostname-only signals.
    selected=("len_host","host_labels","host_digits","host_hyphens","host_max_label",
              "ip_literal","host_punycode","host_entropy")
    indexes=[FEATURES.index(n) for n in selected]
    x[:,[i for i in range(len(FEATURES)) if i not in indexes]]=0
    scaler=StandardScaler().fit(x[train])
    model=LogisticRegression(max_iter=1000,C=1.0,random_state=0).fit(scaler.transform(x[train]),y[train])
    weights=model.coef_[0]/scaler.scale_; bias=float(model.intercept_[0]-np.dot(weights,scaler.mean_))
    v=model.predict_proba(scaler.transform(x[val]))[:,1]
    review=choose_threshold(y[val],v,0.05); high=choose_threshold(y[val],v,0.01)
    if not 0<review<high<1: raise SystemExit("invalid thresholds")
    doc={"format":"paker-url-logistic-v1","schema":SCHEMA,"features":list(FEATURES),
         "weights":weights.tolist(),"bias":bias,"review_threshold":review,"high_threshold":high}
    blob=(json.dumps(doc,sort_keys=True,indent=2,allow_nan=False)+"\n").encode()
    runtime=UrlModel.from_bytes(blob,hashlib.sha256(blob).hexdigest())
    # Compare independently exported inference to sklearn.
    s=model.predict_proba(scaler.transform(x[test]))[:,1]
    scores=np.array([runtime.predict(row) for row in x[test]])
    difference=float(np.max(np.abs(scores-s)))
    if difference>1e-10: raise SystemExit("export mismatch")
    stats={"data_sha256":sha,"model_sha256":hashlib.sha256(blob).hexdigest(),"data":summary,
           "splits":{name:{"n":int(m.sum()),"phishing":int(y[m].sum()),
                           "domain_groups":len({g for g,keep in zip(groups,m) if keep})}
                     for name,m in zip(("train","validation","test"),masks)},
           "validation":{"review":metrics(y[val],v,review),"high":metrics(y[val],v,high)},
           "test":{"review":metrics(y[test],scores,review),"high":metrics(y[test],scores,high),
                   "roc_auc":float(roc_auc_score(y[test],scores)),
                   "average_precision":float(average_precision_score(y[test],scores))},
           "max_export_difference":difference,"selected_features":list(selected),
           "limitations":"Domain-grouped same-source holdout; no temporal/external validation; hostname morphology only; score not calibrated."}
    a.model.write_bytes(blob); a.metrics.write_text(json.dumps(stats,indent=2)+"\n")
    print(json.dumps(stats,indent=2))
if __name__=="__main__": main()
