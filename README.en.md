# AI Security by Paker 0.24.1-beta.1

A second-opinion scanner and scam checker for Windows. It works next to your antivirus and does not replace it. No account, ads or fees.

> Beta. Keep Microsoft Defender or another antivirus turned on. No independent laboratory has measured detection.

- **Quick scan** of Downloads and Desktop, plus files, folders and USB drives.
- **Two engines:** Microsoft Defender built into Windows and, after you agree to the download, ClamAV.
- **Quarantine** with restore and permanent deletion.
- **Is this a scam?** Checks pasted messages, links and commands, including fake CAPTCHA (ClickFix) traps.
- **Scam site blocking** across Windows, only with your consent, using the DNS4EU and Quad9 filters.
- **Startup review**, scan history, Explorer right-click scan, light and dark themes, 14 languages.

Files, messages and addresses are checked on your computer and are not uploaded. The app goes online only after your consent, to fetch ClamAV, its signatures and the CERT Polska warning list. There is no real-time blocking, and finding nothing does not prove that a file is safe.

From source (Python 3.11+ with Tk): `python -m desktop.app`. Tests: `python -m unittest discover -s tests`.

Publisher: PakerSoft, [pakersoft.com](https://pakersoft.com/). GPL-3.0-only, no warranty.
