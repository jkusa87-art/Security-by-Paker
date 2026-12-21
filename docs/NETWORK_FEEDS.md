# Network data feeds / Pobieranie baz — 0.12 alpha

## Warning list / Lista Ostrzeżeń
Source: public active text v2, one domain per line,
https://hole.cert.pl/domains/v2/domains.txt .
Reference and conditions:
https://wiedza.cert.pl/systemy-cert-polska/uslugi/lista-ostrzezen/
and https://cert.pl/posts/2025/01/wycofanie-pierwszej-wersji-listy/ .
Provider permits use, including commercial use, without completeness or
accuracy warranties. No affiliation, partnership, certification,
recommendation or support by CERT Polska or NASK-PIB is implied.
No provider logo, data bundle, or copied source article.

Session-only explicit opt-in; first download on enable, start another
attempt five minutes after the preceding start, if not already running.
Disable immediately clears the snapshot and signals cancellation of
in-flight download; close waits for the worker. No startup worker or
persisted consent. A successful response completely replaces the previous
snapshot (never merge deleted domains). Expiry five minutes after receive
using monotonic time. Last valid snapshot can remain until expiry after a
refresh error; error visible. No stale lookup, no presumption of safety.
32 MiB/500,000 unique domains, bounded total rows, UTF-8 ASCII DNS labels
(including punycode), no blank/invalid records or empty result. Invalid
data is rejected as a whole; real endpoint format/size needs validation.
Local check uses full host and suffix on label boundaries; no registrable
domain approximation, no wildcards, no public suffix filtering.
Non-ASCII URL hosts and address literals are unsupported to avoid
normalization ambiguity; punycode may be checked. The pre-existing lexical
model has independent normalization and limitations. Pasted message
extractor considers first 20 explicit HTTP(S) links with conservative
token/punctuation handling. No URL unshortening, QR decoding, navigation,
DNS lookup of checked links, background communication monitoring or
network blocking. Counts only; no raw content in result.
The list is authenticated only by the public HTTPS server certificate,
not Ed25519 or an independent signature. Transport/data poisoning via a
compromised provider, trust store, system or cache cannot be excluded.

## Signed hash update
First pin trusted issuer offline using 0.11 import. Explicit update with
base directory URL ending slash. Only fixed public HTTPS GET paths:
manifest.json (16 KiB), manifest.sig (64 bytes), indicators.tsv (exact
signed size up to 16 MiB). Authenticate manifest signature, lifetime,
size and sequence BEFORE downloading payload. An identical still-valid
manifest/signature matching local state is a no-op, otherwise a higher
sequence required. Store revalidates signature, data hash and size,
format, lifetime, pin and sequence under exclusive lock, then replaces
previous verified state. No trust-on-first-use, no network keys, no
production issuer, no key rotation. No service/automatic signed-hash
schedule; can be invoked explicitly via GUI or CLI:
```sh
python -m shared --signed-feed-store "/path/to/indicators" --update-signed-feed "https://issuer.example.org/feed/"
```
This example is fictitious; not a configured source. Cancellation is
best effort during download; already committed verified state is not
rolled back. No credential-bearing URLs. No code download or execution.

## Transport
Python stdlib TLS verification and hostname authentication, minimum TLS
1.2; public DNS answers only, fixed port 443, vetted resolved address
used for actual socket. No redirects, proxies, cookies, credentials,
compression, unknown HTTP framing, ambiguous lengths, or other methods.
Bounded bytes per operation, lower short I/O timeout and wall-clock 25 s
limit in separate isolated Python worker (up to three downloads in
signed update). Explicit HTTPS source only; never network from untrusted
analyzed text. Network source learns ordinary request metadata; sensitive
contents are never transmitted. No guarantee against a locally compromised
operating system, DNS/CA compromise or provider compromise. Some
corporate proxies or non-conforming/large feeds may be unsupported.

## Validation scope
Local TLS loopback tests use ephemeral certificates, validate correct
hostname and rejection of wrong hostname/untrusted certificate.
Synthetic list and signed hash fixtures; not real phishing samples.
Production CERT endpoint full download was not exercised in restricted
execution network. This is a source preview; no signed APK/EXE, no
full Windows GUI/NTFS, Android, ClamAV/YARA or malware coverage test.


0.13: Android has a separate consent-based HTTPS warning-list implementation; see [Android warning list](ANDROID_WARNING_LIST.md). Desktop signed-feed transport is unchanged.
