# AI Link — model card 0.3.0-alpha

**Experimental additional signal, not a blocking decision or malware verdict.**
Actual training archive: official UCI PhiUSIIL Phishing URL (Website), 2024,
https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset .
Authors Arvind Prasad and Shalini Chandra; CC BY 4.0. Dataset downloaded from
the UCI link on 20 December 2026. SHA256 is in url-model-metrics.json (locally
measured archive hash, not independently signed by the publisher). No target
links were opened or transmitted. The archive is not bundled with the app.

235,795 rows; 4 unsupported addresses, 425 duplicates, 235,366 used.
Train/validation/test: 169,445 / 34,233 / 31,688 rows. Group hashing by
approximate registrable domain keeps these groups disjoint; no full PSL,
no external or chronological holdout. Only URL and label columns used
(1 legitimate, 0 phishing). Label provenance is the source dataset.
Training is logistic regression; numerical-only JSON with pinned hash.
Eight hostname morphology features retained; other coefficients zero.
The first full-URL model had 99.55% test recall with 1.34% FPR, but was rejected
because ordinary reserved domains changed score radically with www or a
trailing slash. The retained model ignores these format artifacts.
Retained classifier scores host shape only; heuristic structural observations
(credentials, IP literals, Punycode, explicit port) are reported separately.
Those observations are not proof of maliciousness.

| Held-out threshold | Recall | FPR | Precision | Model-only accuracy |
|---|---:|---:|---:|---:|
| Review | 39.05% | 6.40% | 76.01% | 74.95% |
| High | 26.73% | 1.73% | 88.92% | 73.81% |

High threshold confusion matrix: TP 2896, FP 361, TN 20494, FN 7937.
Review threshold: TP 4230, FP 1335, TN 19520, FN 6603. ROC AUC 0.6802.
Scores are not calibrated malware or scam probabilities. Metrics exclude
extra structural flags, URL parse failures and any other engine. The
model misses most phishing in the holdout; it is not fit for automatic
blocking. Future validation must measure external/time-shifted datasets,
representative benign paths, regional websites and adversarial examples.

Reproduce with Python NumPy/scikit-learn training dependencies:
`python dev/train_url_ai.py DATA.zip --expected-sha256 0a639fd03aea6308c5b1c10c92aa23c2ce1505447a9137271865cd0badc9a59a --model new-model.json --metrics new-metrics.json`.
Bundled model digest: 121c7b35c84133cb4a7515180a1f9c9c0f131520b5dac7c68f901ca75aac28e4.
Numerical runtime vs sklearn max difference 9.99e-16 on test.
Android subset rejects raw Unicode, IPv6 and ambiguous syntax; no DNS/HTTP.
