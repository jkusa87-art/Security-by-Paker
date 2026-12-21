# Build validation / Pakiety testowe (0.14 alpha)

Source-only public release. The dedicated GitHub Actions workflow runs in the
existing Paker website repository, limited to this preview archive. It does
not write a catalog entry, change Play Protect, access signing secrets or
deploy any package automatically. The source archive is verified by SHA-256
before extraction. Dependency versions are pinned for primary build tools;
transitive versions are recorded, not claimed bit-for-bit reproducible.

Windows: Python 3.12, x64, PyInstaller one-folder GUI and independent console
worker for the existing feed and YARA protocols; never reuse frozen
sys.executable as a Python interpreter. Child paths are fixed relative to the
bundle. The test only uses synthetic inputs (no live domain lookup or malware).
The 0.14 frozen preview did not launch an external ClamAV executable because the
PyInstaller DLL environment needs an integration audit first. Source behavior
is unchanged. No elevation, system service, startup registration, updater,
security configuration changes or silent automatic installs on user machines.
CI-only per-user setup/uninstall tests use a fresh temporary directory.
To build on a trusted fresh Windows environment with Inno Setup 6 installed:
`python -m pip install -r requirements-build.txt` then
`python dev/build_windows.py path-to-original-source.zip`.
Outputs remain unsigned TEST ONLY. Do not ignore SmartScreen/endpoint warnings.

Android: Java 17, SDK 35, Gradle 8.9, AGP 8.7.3. CI compiles and lints debug
and compiles unsigned release. The debug certificate is disposable and
must not become a release signing identity. No sensitive permission added.
No device-wide antivirus, SMS surveillance or automatic message collection.

Stable catalog promotion requires verified installer hashes, production
signatures and compatibility tests, real platform and endpoint tests,
independent security and licensing review, and explicit release records.
Until then, Paker Manager must not offer these unsigned test packages as
stable automatic downloads.

0.14.1: native Windows identity fix after 0.14 CI failure; see FILE_ID_INFO in Microsoft Win32 documentation. No claim of success until new Windows CI completes.


0.15.0: Windows worker adds a fixed ClamAV protocol. The CI runner fetches
the official ClamAV 1.5.5 archive pinned by SHA-256, uses a disposable
synthetic database, and tests both the packaged and installed GUI. ClamAV
is not bundled. A separate CERT Polska live HTTPS compatibility check reports
only the domain count or failure, no raw list or user data. See workflow
results for actual outcomes. Stable signing and endpoint testing remain necessary.


0.16.0: CI uses the same vendor-pinned ClamAV 1.5.5 archive. Synthetic
signature match must remain detected; the non-match must now be incomplete
because the test DB lacks main/daily CVD/CLD. Unit tests cover header metadata
states, change detection and subprocess output cap. Full current production
signature database validation and physical-device/security effectiveness
tests remain pending.


0.17.0: CI also invokes the source CLI against the same pinned real
ClamAV engine and disposable synthetic signatures. The CLI must accept
the explicit database path, retain the synthetic positive result, mark
the non-match incomplete, and report a partial scan. Filesystem tests
exercise visit limits, post-hash changes, directory edits, layer errors,
placeholder checks and unchanged schema-1 result serialization.
No physical-device, full production signature database, adversarial
filesystem or malware-effectiveness benchmark is claimed.

0.18.0: Windows test bundle and installed smoke test additionally call
the pinned vendor's FreshClam `--version` via the same restricted worker
as the updater. A separate bounded CI-only attempt contacts the official
database service in disposable storage. Its printed status must be read:
a CDN failure or timeout does not establish a successful production
database update and is not retried through alternative hosts.

0.19.0: the bounded one-shot FreshClam CI attempt distinguishes diagnostic
output and time limits. No retry through another host or bypass. The worker
reserves a durable cooldown in the per-user app state folder before network
access; regression coverage includes clock rollback and invalid state.


## 0.20.0-beta.1 — validation of future Windows release identity

The existing NSIS Preview remains unchanged in identity and output directory.
On disposable GitHub-hosted CI only, the same validated application payload is
also compiled as an **unsigned release-identity candidate**. Its distinct
HKCU uninstall key is `PakerSecurity`, install directory is `AI Security by
Paker`, and its own marker prevents installing into the Preview folder or vice
versa. CI checks the actual registrations, both directions of cross-channel
rejection (all installed hashes unchanged), local packaged engine smoke,
locked-library update rejection and retry, same-candidate reinstall, and
non-destructive uninstallation while preserving the Preview registration.
The candidate remains in `release-candidate/` with TEST-ONLY information and a
SHA-256 manifest; no upload or auto-install on a real device. It is not a
production-signed package or evidence of upgrading a prior stable release.
Preview and candidate must not be used concurrently: their user settings/cache
are intentionally shared across the same user's installations. Do not remove
an existing Preview installation automatically. Before distribution, obtain
actual Authenticode signing and validate the final signed bytes, installer
lifecycle and all independent release acceptance gates.
