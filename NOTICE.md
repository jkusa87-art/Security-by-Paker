# Notice
AI Security by Paker — independent experimental scanner project for PakerSoft (pakersoft.com).
Project source is intended for GPL-3.0-only. ClamAV is an optional,
separately installed third-party product; it is not redistributed here.
EICAR is a standardized harmless test file; the project includes its SHA-256
only, no test executable or malware sample.
No affiliation with or endorsement by Google, VirusTotal or Cisco Talos.

The bundled Paker profile model is trained locally on generated harmless data.
scikit-learn and NumPy are training-only tools, not bundled or runtime
dependencies. EMBER2024 is a separately cited future research dataset;
its features, executables and third-party models are not redistributed.

URL model: derived from Prasad, A. & Chandra, S. (2024), PhiUSIIL Phishing
URL (Website), UCI Machine Learning Repository, DOI
https://doi.org/10.1016/j.cose.2023.103545. Dataset CC BY 4.0
(https://creativecommons.org/licenses/by/4.0/). Adaptation:
URL-only extraction, de-duplication, group splits, hostname feature
transformation and logistic model training. The original dataset and target
URLs are not redistributed. The adapted model parameters are provided
with attribution under CC BY 4.0; this does not change the GPL source license.
