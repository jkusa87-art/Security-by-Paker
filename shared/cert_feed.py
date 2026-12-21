"""CERT Polska public active-domain list v2; independent warning signal.
Data remains in memory. HTTPS transport, not a Paker-signed hash feed.
GPL-3.0-only. No affiliation, endorsement, or completeness guarantee.
"""
from __future__ import annotations
from dataclasses import dataclass
import io
import re
import time
from .feed_transport import download, MAX_DOWNLOAD
from .url_ai import parse_url
from urllib.parse import urlsplit

SOURCE="https://hole.cert.pl/domains/v2/domains.txt"
FRESH_SECONDS=300
MAX_DOMAINS=500_000
LABEL=re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")


def canonical_domain(domain):
    if not isinstance(domain,str) or not domain.isascii() or not 1<=len(domain)<=253 or any(c.isspace() or not c.isprintable() for c in domain):
        raise ValueError("cert_domain_format")
    # DNS names in active TXT list, not URLs, ports, IPs, wildcards or comments.
    host=domain.lower().removesuffix(".")
    labels=host.split(".")
    if (len(host)>253 or len(labels)<2 or not all(LABEL.fullmatch(l) for l in labels)
            or re.fullmatch(r"(?:[0-9]+|0x[0-9a-f]+)",labels[-1])):
        raise ValueError("cert_domain_format")
    return host


def parse_domains(payload):
    if not isinstance(payload,bytes) or not 1<=len(payload)<=MAX_DOWNLOAD:
        raise ValueError("cert_list_limit")
    result=set()
    try:
        for i,line in enumerate(io.StringIO(payload.decode("utf-8"),newline="\n"),1):
            if i>MAX_DOMAINS+1:
                raise ValueError("cert_list_limit")
            if line.endswith("\n"):
                line=line[:-1].removesuffix("\r")
            if not line:
                raise ValueError("cert_domain_format")
            host=canonical_domain(line)
            result.add(host)
            if len(result)>MAX_DOMAINS:
                raise ValueError("cert_list_limit")
    except UnicodeError as e:
        raise ValueError("cert_domain_format") from e
    if not result:
        raise ValueError("cert_list_empty")
    return frozenset(result)


@dataclass(frozen=True)
class CertSnapshot:
    domains: frozenset[str]
    received: float

    def status(self, now=None):
        now=time.monotonic() if now is None else now
        return "active" if 0<=now-self.received<FRESH_SECONDS else "stale"

    def check_parsed(self, parsed, now=None):
        if self.status(now)!="active":
            return "stale"
        if "ip_literal" in parsed.observations:
            return "not_applicable"
        # Full host, not the model's approximate registrable-domain grouping.
        host=urlsplit(parsed.canonical).hostname
        if not host:
            return "unavailable"
        labels=host.split(".")
        return "match" if any(".".join(labels[i:]) in self.domains for i in range(len(labels)-1)) else "no_match"


def fetch_cert(*,stop=None):
    data=download(SOURCE,MAX_DOWNLOAD,stop=stop)
    received=time.monotonic()
    domains=parse_domains(data)
    if stop is not None and stop.is_set():
        raise ValueError("download_cancelled")
    return CertSnapshot(domains,received)


def inspect_with_cert(raw, snapshot=None, *, enabled=False, model=None):
    # Do not change the legacy offline API or send the URL to the network.
    from .url_ai import inspect_url
    result=inspect_url(raw,model)
    signal=check_text_url(raw,snapshot,enabled=enabled)
    result["cert_list"]=signal
    if signal=="match":
        result["status"]="high_signal"
    return result

def check_text_url(raw,snapshot,*,enabled):
    if not enabled:
        return "off"
    if snapshot is None:
        return "unavailable"
    if snapshot.status()!="active":
        return "stale"
    if not (urlsplit(raw).hostname or "").isascii():
        return "not_applicable"  # avoid IDNA2003/modern browser ambiguity
    return snapshot.check_parsed(parse_url(raw))


LINK_LIMIT=20
LINK_PATTERN=re.compile(r"(?i)(?<![a-z0-9])https?://[^\s<>\"']+")

def inspect_message_with_cert(raw,snapshot=None,*,enabled=False):
    from .scam import inspect_message
    result=inspect_message(raw)
    signal="off" if not enabled else "unavailable" if snapshot is None else snapshot.status()
    matches=checked=unsupported=0
    truncated=False
    if signal=="active":
        for i,m in enumerate(LINK_PATTERN.finditer(raw)):
            if i>=LINK_LIMIT:
                truncated=True
                break
            candidate=m.group(0).rstrip(".,;!?)]}")
            try: verdict=check_text_url(candidate,snapshot,enabled=True)
            except ValueError:
                unsupported+=1
                continue
            if verdict=="stale":
                signal="stale"
                break
            if verdict in ("match","no_match"):
                checked+=1
                matches+=verdict=="match"
            else:
                unsupported+=1
        # A match made while fresh remains an observed warning. Incomplete
        # parsing or expiry must not indicate a clean message.
        if matches:
            result["status"]="strong_signals"
    result["cert_list"]=signal
    result["cert_matches"]=matches
    result["cert_checked"]=checked
    result["cert_unsupported"]=unsupported
    result["cert_truncated"]=truncated
    return result
