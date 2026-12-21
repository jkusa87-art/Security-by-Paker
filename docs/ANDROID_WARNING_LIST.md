# Android warning list / Lista Ostrzeżeń — 0.13 alpha

Public data source: https://hole.cert.pl/domains/v2/domains.txt
Reference: https://wiedza.cert.pl/systemy-cert-polska/uslugi/lista-ostrzezen/
Independent use, no CERT Polska or NASK affiliation, certification or guarantee.

The default is off. From the 0.20.0-beta.1 Android candidate, the first main-screen
launch offers a one-time explicit choice; refusing or dismissing it never starts a
request. The opt-in is remembered locally (two boolean preferences: offer seen and
enabled) until revoked via Databases or message review. A single shared in-memory
public snapshot is reused while fresh between link/message screens. Refresh work
runs only while at least one supported Activity is visible. Leaving the last screen
cancels the timer and pending HTTP work and invalidates late results; a fresh public
snapshot can be reused on return. Disabling clears the snapshot and cancels work.
No domain list is stored on disk, no background service. Network timeouts are 6s connect/read and a 30s elapsed-time check while
parsing; DNS, TLS and system scheduling may exceed the latter. Cancellation
is best-effort at transport level; the inactive UI can never adopt a late result.

Only fixed HTTPS GET, with platform TLS / system trust anchors, no redirect,
no configured proxy, no upload, no HTTP cleartext, no compressed response,
and fail-closed checks for missing or ambiguous length/transfer encoding. Platform-level
network state and DNS still have normal visibility. The Android transport is
not the same as the desktop stricter DNS-vetting transport. No statement of
certificate pinning or end-to-end hard network deadline is made.

Limits: 16 MiB and 250,000 rows including duplicates; reject the whole response
on invalid/oversized/truncated data. An overly large current public list would
be unavailable on Android. The snapshot is fresh for five minutes measured
using elapsed realtime. During refresh there is no active snapshot; a failed
refresh leaves the list unavailable, not safe. ASCII domain labels only,
Punycode accepted, exact/suffix by DNS label, no IPs, raw Unicode hostnames,
credentials, wildcards or ambiguous hosts. URL lexical score remains separate.
Message lookup: at most 20 explicit HTTP(S) links; counts only, no raw links in
the result. This is a warning, not a blocking VPN, text monitor or guarantee.

Tests: 63 portable Java checks including synthetic domain and mocked HTTPS
responses, invalid rows, length limits, redirects, stale data and cancellation
before network. The candidate includes Android emulator instrumentation for consent, lifecycle, sharing, and late responses using synthetic transport fixtures. Physical-device regression of the new consent flow is required.
No production signed Android package, no claim of certification.
