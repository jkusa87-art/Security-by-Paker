# AI Security by Paker 0.20.0-beta.1

> Development candidate 0.20.0-beta.1 — [readiness gates](docs/BETA_READINESS.md). Not a stable release.
Experimental, read-only on-demand scanner, **not a complete antivirus**.
Keep existing antivirus protection and Play Protect enabled. No account,
uploads, automatic remediation or payment. Python 3.11+ with Tk is required
for the desktop prototype:

```sh
python -m desktop.app
python -m shared path/to/file
python -m shared --ai-demo path/to/file
python -m unittest discover -s tests -v
```

Hash lookup uses a known EICAR test hash and optional user-provided TSV lists.
Without an installed, explicitly selected trusted ClamAV engine, a non-match
is unknown, not clean. ClamAV and its signature data are not embedded; the Windows candidate can provision the pinned official engine and use FreshClam after revocable consent.
A match from an imported list is a review signal only.

AI Lab is optional: off by default on Android, enabled by default on the current desktop candidate if available, and reversible. It runs a genuine trained logistic
classifier locally, but the training and holdout are harmless synthetic
byte profiles. Its score is not a probability of malware, it never changes
the security verdict, and it requires no internet or account. The experimental
research training/import pipeline accepts curated histogram-only data; it
has not been validated on actual malware. See [model card](docs/AI_MODEL.md).

Android RC25 is a native app with three views, a language and theme selector,
and selected-file scanning via the system picker. It includes SHA-256, EICAR
(test), 51 historical indicators and an optional persistent manual list.
No ClamAV, YARA, vault or installed-app scanning on Android. A non-match
remains unknown. INTERNET is declared for consent-based public database
updates; PHF1 stays disabled until the publisher key is configured. No broad
storage, SMS, microphone, notification or accessibility permission is requested.
Package `io.github.jkusa87art.security`, versionCode 25, versionName
`0.20.0-beta.1`. The signed test candidate passed the RC22 upgrade on an
emulator, and the owner reports a successful in-place phone upgrade. Windows
CI exercised the packaged local engines, installation and uninstall; the
setup is not production-signed. No public release yet. See [Polish README](README.md),
[readiness](docs/BETA_READINESS.md) and [test record](docs/TESTS.md).

## Development history (historical statements, not current test status)

## v0.3 additions (experimental)
- Local URL hostname morphology classifier trained on UCI PhiUSIIL; no browsing.
  Held-out same-source model-only high alert recall 26.73%, FPR 1.73%.
- User-initiated Anti-Scam message analysis using contextual rules (Polish-first),
  not an ML language model. Android share/paste UI, no background monitoring.
- Local password generator using cryptographic randomness; **no vault or autofill**.
  Do not use prototype secrets for critical accounts.
- Core tested; Android APK/install and desktop graphical UX not verified.

## v0.4 additions
Bounded read-only APK archive metadata, not signature verification; offline
detached Ed25519 indicator envelope verification using an independently trusted
key fingerprint and a supplied minimum sequence; public web Anti-Scam demo
generated from the same contextual rules (no network submission). Source
only; no signed APK or installer. See RELEASE_DATA_AND_APK.md.

## 0.5 — localized module names and expanded Anti-Scam
Polish and English module labels are consistent across the desktop UI, Android
resources and the public preview. New messages can be flagged for parcel fee or
address requests, suspicious investment promises and account-warning links.
Specific advice IDs and rule conditions are defined once and exported to Java
and JavaScript. All analysis remains local. This is a rule-based prototype,
not an independent fraud detection accuracy study or protection guarantee.
Banking and remote access protection are limited to message analysis. Family
protection and a password vault are planned, not implemented.

## 0.6 — experimental desktop password manager
The separately launched Python/Tk process supports encrypting and opening
local snapshots using the optional cryptography backend (Argon2id and
AES-256-GCM). Save creates a new file, never overwriting or removing old
copies. A masked entry can be revealed temporarily and idle expiry clears
the working copy. For fictitious data only; the custom snapshot container
has not been independently audited. No Android vault, browser import,
autofill, cloud synchronization, or password recovery. See docs/VAULT_PREVIEW.md.

## 0.7 — Family protection and senior mode
A large-text interface and a six-question manual conversation checklist
(yes / no / not sure). No call recording or passive monitoring. Android
source includes an explicitly configured local trusted number, a confirmation
preview, and system dialer or SMS composer; the user makes the call or sends
the draft themselves. Windows/Linux and web provide a fixed help message
for manual sharing. No original conversation, codes, checklist results, or
background alerts are sent. The Android app still needs full SDK/device testing.

## 0.8 — Folder monitoring (Windows/Linux)
Opt in to a single selected, non-recursive folder, such as Downloads.
Existing, new and changed direct files are checked after two consistent
metadata observations, using the configured hash list, optional trusted
ClamAV and optional experimental AI Lab. Limit: 1,000 entries, 64 MiB per
file and 8 files per cycle. Links, unsupported objects and recognized
offline objects are omitted. Windows fixed drives only. Works only while
the window is open; no automatic deletion, quarantine, pre-execution
blocking, startup service, uploads or saved monitor history. Keep your
existing antivirus enabled. Windows GUI and actual ClamAV tests remain
pending. [Design and limits](docs/FOLDER_MONITOR.md).

## 0.9 — Encrypted incident copy (experimental)
A selected manual scan result (detection, review or test, known SHA-256,
up to 16 MiB) can be copied into an authenticated .paker-isolated container
after rechecking content. Argon2id and AES-256-GCM, with fresh salt/nonce.
Verify copy authenticates and rechecks the digest without writing plaintext.
Recovery requires an explicit decision and passphrase and writes a new
.paker-recovered file only; it does not restore original names, execute,
overwrite, remove or move the original. Optional tested encryption backend
in requirements-vault.txt, no fallback. **Not quarantine of the original.
Harmless test data only.** Keep your existing antivirus enabled.
[Format and limitations](docs/ISOLATION_COPY.md).

## 0.10 — File signals and optional YARA rules
Desktop scan and folder monitoring now check a bounded header and filename.
PE/ELF-like signatures in media/document names, deceptive double extensions,
and directional Unicode controls are review signals, not malware verdicts.
Optional YARA checks the same hashed bytes (up to 16 MiB) in a separate,
time-limited process; explicitly selected ASCII text rules only, up to 128
KiB, no includes/imports. Install the optional pinned package in the app's
environment: `python -m pip install -r requirements-yara.txt`.
`examples/harmless-demo.yar` is a synthetic rule, not a threat database.
Use Load YARA rules / CLI `--yara-rules`. Missing or invalid engine/rules
are rejected; no match is unknown and matches require review.
**Real YARA backend was not tested in this environment because package
download timed out.** Protocol/mock checks and file-signal tests were run.
[Design and limits](docs/DETECTION_LAYERS.md).

## 0.11 — Signed threat database (Windows/Linux)
Install the optional pinned requirements-indicators.txt, then select
Import signed database. First import requires an independently verified
Ed25519 public key, its SHA-256 fingerprint and a minimum sequence.
Subsequent imports require the pinned key, a strictly newer sequence,
valid signature, verified payload and current validity window. Local
storage uses a single bounded signed envelope with a no-clobber first
write and atomic replacement on update. Expired or invalid stores produce
incomplete evidence; matches are review signals only. No production key
or live feed, network requests, automatic updates, or Android support.
[Format and limitations](docs/SIGNED_FEEDS.md).

## 0.12 — Optional network data updates and domain reputation
Windows/Linux only. Enable warning list explicitly for this session
to fetch the current public CERT Polska v2 active-domain list, refresh
every five minutes, and discard it at exit or disable. In-memory exact
domain or ancestor lookup for manually checked HTTP(S) links and up to
20 explicit URLs extracted from pasted messages; no navigation, uploads,
message access or network blocking. Stale/unavailable data cannot yield a
reputation non-match. No affiliation, recommendation, or guarantee.
The separate signed-hash updater accepts only a user-selected HTTPS base
URL and an already pinned publisher. Authenticate manifest and sequence
before downloading its payload; verify again inside the local store
update. No production hash publisher, executable updates, or credentials.
Tests use real local TLS and ephemeral signing keys; production endpoint
download and actual Windows/Android builds were not verified.
[Design and limits](docs/NETWORK_FEEDS.md).


## 0.13 — Android warning list
From candidate 0.20.0-beta.1, a revocable explicit opt-in is remembered locally; the public CERT Polska warning list refreshes every five minutes only while a supported Activity is visible. Fresh public data is shared in RAM across link and message screens. Local in-memory domain and subdomain lookup never sends checked URLs or messages. Limits: 16 MiB / 250,000 rows, 20 explicit links per message. Unavailable, stale and unsupported checks are disclosed. No site blocking or monitoring other apps. Portable Java and simulated HTTPS tests only; actual endpoint and Android device testing are pending. Source release, not an installer. See [Android warning list](docs/ANDROID_WARNING_LIST.md).


## 0.14 — Preview package build
Fixed GUI and console-worker entry points; a Windows x64 test setup recipe
with Polish and English installer languages, per-user install, no elevation,
autostart or security bypass. The bundled preview does not launch external
ClamAV until frozen-runtime integration is audited; source mode is unchanged.
Windows build and install/uninstall smoke tests and Android compile/lint
are CI gates. Debug and unsigned builds are never stable catalog entries.
See [build preview](docs/BUILD_PREVIEW.md).

## 0.14.1 — Windows file identity
0.14 Android compile/lint succeeded, while Windows CI blocked on file
identity tests. This patch compares Windows handle metadata consistently
for paths and descriptors (volume serial, 128-bit file ID, size, last
write/change time); missing metadata fails closed. UTF-8 and JDK 17
configuration corrected in Windows CI. No bypass of replacement checks.


## 0.15.0 — Optional ClamAV in the Windows preview
Explicitly select a trusted, separately installed engine and its current
signature directory. ClamAV is not bundled. An isolated Windows worker
restores the normal DLL search and contains the process tree in a Job Object.
Paker does not update the signature database. Missing or failed scans remain
incomplete. CI uses harmless synthetic signatures, not a malware benchmark.


## 0.16.0 — Signature database status and conservative scan results
Explicitly select a trusted engine and its database directory on Windows/Linux.
The signature database check reads 512-byte main/daily CVD or CLD headers
and displays the claimed daily version and UTC date. It is not independent
cryptographic verification. Missing, ambiguous, malformed, future-dated,
more-than-seven-day-old daily headers, or main/daily replacement during
scanning make a non-match incomplete. Positive findings remain visible.
An unambiguous scan summary and nonzero signature count are required.
Windows rejects non-fixed drives; POSIX cancellation kills the process
group. Output is bounded using the temporary file size. The engine can be
disconnected without restarting. Paker does not update databases; use
official FreshClam. Metadata tests use synthetic headers; CI uses real
ClamAV with a harmless custom signature, not a fully current production DB.


## 0.17.0 — Scan reliability and coverage reporting
Traversal counts empty directories and all other visited items (50,000
visits, separate 10,000 result limit, depth 64). Empty selections,
directory changes and disclosed offline/cloud recall attributes are
reported instead of silently appearing complete. Placeholder skipping
is best-effort, not a guarantee for every cloud provider. File identity
is rechecked before and after analysis even for hash-only scans. Optional
layer errors or invalid replies do not erase independent positive findings
or stop the next file; AI model failures remain separate from verdicts.
JSON schema 1 adds an execution/coverage summary and the PL/EN GUI shows
hashed, detected, review, limited and unknown counts. The CLI requires
`--clamav-db` together with `--clamav` to select the trusted database.
These are best-effort metadata protections, not an adversarial sandbox.

## 0.18.0 — Optional Windows FreshClam update

Select an official trusted ClamAV installation and either the separate
per-user Paker cache or an existing trusted database. **Update ClamAV**
asks before downloading public signatures using the installation's
sibling `freshclam.exe`. After FreshClam succeeds and the header is recent,
Paker selects its own cache, not the existing external database. Optional
session-only auto-updates run when open and idle, at least six hours apart,
with 24-hour session backoff following failure or cancellation. No service,
automatic engine installation, elevated privileges or CDN bypass. FreshClam
performs its own tests; Paker's metadata check is not cryptographic
authentication. Interrupted updates may leave temporary files; unexpected
entries are refused, not deleted. Windows preview only; not Android.

## 0.19.0 — Update and monitor reliability

The Windows updater distinguishes time and diagnostic-output limits, provider
restrictions, local cooldown, and invalid local cache/state. FreshClam uses
quiet output, retaining exit codes; the worker atomically reserves a durable
cooldown before contacting the service, including on interruption or restart.
This supplements, never bypasses, FreshClam's own cooldown. An unchanged
recent cache is distinguished from a new download.

The explicit single-folder monitor retries transient read/engine errors up to
twice (30 and 120 s), prioritizes new observations, resets retry state on a
changed fingerprint, and reports waiting retries in PL/EN. It remains
read-only and is not on-access blocking or a background service.

## Unreleased development changes

- Explicit, session-only Windows process review using limited metadata.
  No process memory, command lines, automatic file scans, background service or blocking.
  Known remote-support image names and temporary/default Downloads or unusual
  system-like image paths are review hints, never a threat or safety verdict.
  Bounded snapshots may miss short-lived or inaccessible processes.
- An explicit remote-access message check may show an additional hint if
  a fresh process observation contains a matching remote-support name.
  This does not confirm a connection or a relationship with the message.
- Work is accumulated on a development branch; no installer or version release
  for each change.

### Next unreleased development batch

Rotating process queries, conservative identity tracking across incomplete
snapshots, document-like executable names and default Startup directory hints.
Search, filter and sort observations; a bounded 50-event history remains in
session memory without paths. Observations stale after twelve seconds.
Only with separate confirmation, scan one executable on a fixed local drive,
revalidating PID, creation time and path before and after the read.
The on-disk executable may not match the loaded image; no memory scan or
process control. Expanded PL/EN remote-support scam patterns and actionable
guidance are shared between the desktop, Android and web manual checkers.

## Next 50 unreleased changes

Twenty PL/EN scam scenarios, ten file-name/header review improvements, and
twenty manual-review, UI and process-monitor corrections. See the
[development checklist](docs/DEVELOPMENT_BATCH_50.md). No public release,
automated message access, call recording, process blocking or new Android
permissions. Contextual rules and header hints are not fraud/malware verdicts.

## 0.20.0-beta.1 candidate — automatic protection setup (Windows)

The initial bundled YARA review-only rules and experimental local AI lab are
enabled by default when their components are available. SHA-256 and EICAR
remain local. With one revocable consent, the app downloads the pinned
official Windows x64 ClamAV 1.5.5 ZIP, checks SHA-256, validates all extracted
files, extracts the vendor layout without debug symbols, and uses FreshClam to provision its separate managed signature cache.
The first download may take several minutes; no admin or manual engine
installation is required. Cached package contents are rechecked before
attachment on future launches. A new engine version requires a verified app
update. Signature updates respect publisher restrictions and durable backoff;
the CERT Polska bulk warning list refreshes while the app is open. Decline
or disable automatic downloads in Engines and databases. Offline, stale,
failed and invalid cache states are not presented as full protection.
There is no production signed custom indicator provider; pinned-key manual
import remains optional. No private-data scans, background services, monitoring
or blocking are automatically started. Keep your existing antivirus enabled.

The interactive setup defaults to launching the app at Finish; the user can
uncheck it. Silent installations do not launch the GUI.
