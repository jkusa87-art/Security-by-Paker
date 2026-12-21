"""One explicitly authorized HTTPS update of an already pinned hash database.
No automatic trust bootstrap, no program code updates. GPL-3.0-only.
"""
from __future__ import annotations
import base64
from dataclasses import dataclass
import hmac
from .bundles import MANIFEST_LIMIT,verify_manifest
from .feed_transport import download,https_url,DownloadError


def base_url(raw):
    url=https_url(raw)
    if not url.endswith("/"):
        raise DownloadError("download_url_invalid")
    # Child paths are fixed and also independently validated by transport.
    https_url(url+"manifest.json")
    https_url(url+"manifest.sig")
    https_url(url+"indicators.tsv")
    return url


@dataclass(frozen=True)
class UpdateResult:
    status:str
    snapshot:object


def update_feed(store,source,*,stop=None,now=None):
    base=base_url(source)
    # No network unless an existing, structurally and cryptographically
    # verified local trust state is available (including expired history).
    if not store.exists():
        raise ValueError("feed_unconfigured")
    old,key,snapshot=store._read()
    seq=snapshot.info["sequence"]
    if stop is not None and stop.is_set():
        raise DownloadError("download_cancelled")
    manifest=download(base+"manifest.json",MANIFEST_LIMIT,stop=stop)
    signature=download(base+"manifest.sig",64,stop=stop)
    # Check signature and sequence BEFORE fetching the (larger) payload.
    d=verify_manifest(manifest,signature,key,old["pin"],seq,now)
    if d["sequence"]==seq:
        if not (hmac.compare_digest(manifest,base64.b64decode(old["manifest"],validate=True)) and hmac.compare_digest(signature,base64.b64decode(old["signature"],validate=True))):
            raise ValueError("rollback_or_bad_sequence")
        # No write. Reread because another process may have updated the state.
        if stop is not None and stop.is_set():
            raise DownloadError("download_cancelled")
        latest=store.load()
        if latest is None or latest.status(now)!="active":
            raise ValueError("feed_store_invalid")
        if latest.info["key_sha256"]!=old["pin"] or latest.info["sequence"]!=seq or latest.info["payload_sha256"]!=d["payload_sha256"]:
            raise ValueError("feed_store_changed")
        return UpdateResult("unchanged",latest)
    if d["payload_size"]==0:
        raise ValueError("feed_payload_invalid")
    payload=download(base+"indicators.tsv",d["payload_size"],stop=stop)
    if stop is not None and stop.is_set():
        raise DownloadError("download_cancelled")
    # Recheck signature, payload hash, current time, pinned key, and strictly
    # increasing sequence inside the store's exclusive update lock.
    # Require the local key pin selected before downloading to remain identical.
    return UpdateResult("updated",store.install(manifest,signature,payload,now=now,expected_pin=old["pin"]))
