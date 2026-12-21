"""Command line interface. GPL-3.0-only."""
import argparse
import json
from pathlib import Path
import sys
from .ai import demo_model, ProfileModel, MODEL_LIMIT
from .url_ai import inspect_url, MAX_URL
from .scam import inspect_message, MAX_MESSAGE
from .apk import inspect_apk
from .bundles import verify_indicators,MANIFEST_LIMIT,PAYLOAD_LIMIT
from .feeds import FeedStore, bounded_bytes, FeedSnapshot
from .feed_update import update_feed
from .yara_adapter import YaraEngine
from .scanner import ClamAV, local_hashes, scan_paths, report, VERSION, normal_path, file_stat, SkipFile

def main():
    parser = argparse.ArgumentParser(description=f"AI Security by Paker {VERSION} — local on-demand scanner with optional explicit data updates")
    parser.add_argument("paths", nargs="*", type=Path)
    parser.add_argument("--verify-indicators",type=Path,help="Verify local signed indicator envelope without importing")
    parser.add_argument("--payload",type=Path,help="Detached indicator payload")
    parser.add_argument("--signature",type=Path,help="Raw 64-byte detached Ed25519 signature")
    parser.add_argument("--public-key",type=Path,help="Raw 32-byte Ed25519 public key")
    parser.add_argument("--key-sha256",help="Independently trusted public-key SHA-256")
    parser.add_argument("--min-sequence",type=int,help="Minimum acceptable sequence; no persistent state")
    parser.add_argument("--apk-inspect", type=Path, help="Inspect APK archive metadata, not signatures or malware")
    parser.add_argument("--scam-stdin", action="store_true", help="Analyze explicitly supplied text locally; no message history access")
    parser.add_argument("--url-stdin", action="store_true", help="Read one HTTP(S) URL from stdin, no navigation or URL logging")
    parser.add_argument("--hash-list", type=Path, help="Local trusted TSV SHA256<TAB>label")
    parser.add_argument("--clamav", type=Path, help="Explicit path to a trusted installed clamscan")
    parser.add_argument("--clamav-db",type=Path,help="Explicit trusted ClamAV signature database directory (required with --clamav)")
    parser.add_argument("--yara-rules",type=Path,help="Explicitly trusted ASCII YARA source, optional engine; matches require review")
    parser.add_argument("--signed-feed-store",type=Path,help="Explicit local signed feed store; unavailable store is incomplete")
    parser.add_argument("--update-signed-feed",help="Explicit HTTPS base URL for already-pinned signed feed; downloads data only")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--ai-demo", action="store_true", help="Experimental byte-profile ML; NOT a malware verdict")
    group.add_argument("--ai-research-model", type=Path, help="Local numerical research model; NEVER changes the verdict")
    parser.add_argument("--model-sha256", help="Required known SHA-256 for the research model")
    args = parser.parse_args()
    bundle_args=(args.payload,args.signature,args.public_key,args.key_sha256,args.min_sequence)
    if args.update_signed_feed is not None:
        if not args.signed_feed_store or args.verify_indicators or any(x is not None for x in bundle_args) or args.apk_inspect or args.scam_stdin or args.url_stdin or args.paths or args.hash_list or args.clamav or args.clamav_db or args.yara_rules or args.ai_demo or args.ai_research_model or args.model_sha256:
            parser.error("--update-signed-feed requires --signed-feed-store alone")
        try:
            update=update_feed(FeedStore(args.signed_feed_store),args.update_signed_feed)
            print(json.dumps({"status":update.status,"sequence":update.snapshot.info["sequence"],"network_used":True},ensure_ascii=True))
            return 0
        except (OSError,ValueError,SkipFile,RecursionError):
            print(json.dumps({"status":"update_failed","activated_unverified_data":False}))
            return 2
    if args.verify_indicators:
        if args.apk_inspect or args.scam_stdin or args.url_stdin or args.paths or args.hash_list or args.clamav or args.clamav_db or args.yara_rules or args.signed_feed_store or args.ai_demo or args.ai_research_model or args.model_sha256:
            parser.error("--verify-indicators is a separate analysis mode")
        if any(x is None for x in bundle_args):parser.error("all indicator verification parameters are required")
        try:
            result=verify_indicators(bounded_bytes(args.verify_indicators,MANIFEST_LIMIT),
                bounded_bytes(args.signature,64),bounded_bytes(args.public_key,32),args.key_sha256,
                bounded_bytes(args.payload,PAYLOAD_LIMIT),args.min_sequence)
            print(json.dumps(result,ensure_ascii=True,indent=2))
            return 0
        except (OSError,ValueError,SkipFile):
            print(json.dumps({"status":"unverified","imported":False}))
            return 2
    if any(x is not None for x in bundle_args):parser.error("indicator parameters require --verify-indicators")
    if args.apk_inspect:
        if args.scam_stdin or args.url_stdin or args.paths or args.hash_list or args.clamav or args.clamav_db or args.yara_rules or args.signed_feed_store or args.ai_demo or args.ai_research_model or args.model_sha256:
            parser.error("--apk-inspect is a separate analysis mode")
        try:
            result=inspect_apk(args.apk_inspect)
            print(json.dumps(result,ensure_ascii=True,indent=2))
            return 1 if result["status"]=="review" else 2
        except (OSError,ValueError,SkipFile):
            print(json.dumps({"status":"incomplete","signature_status":"unverified","verdict":"not_a_safety_verdict"}))
            return 2
    if args.scam_stdin:
        if args.url_stdin or args.paths or args.hash_list or args.clamav or args.clamav_db or args.yara_rules or args.signed_feed_store or args.ai_demo or args.ai_research_model or args.model_sha256:
            parser.error("--scam-stdin is a separate analysis mode")
        try:
            raw = sys.stdin.read(MAX_MESSAGE+1)
            result=inspect_message(raw)
            print(json.dumps(result,ensure_ascii=True,indent=2))
            return 1 if result["status"] in ("review","strong_signals") else 2
        except (OSError,ValueError):
            print(json.dumps({"status":"incomplete","verdict":"not_a_safety_verdict"}))
            return 2
    if args.url_stdin:
        if args.paths or args.hash_list or args.clamav or args.clamav_db or args.yara_rules or args.signed_feed_store or args.ai_demo or args.ai_research_model or args.model_sha256:
            parser.error("--url-stdin is a separate analysis mode")
        try:
            raw = sys.stdin.readline(MAX_URL + 3).rstrip("\r\n")
            result = inspect_url(raw)
            print(json.dumps(result, ensure_ascii=True, indent=2))
            return 1 if result["status"] in ("review", "high_signal") else 2
        except (OSError, ValueError):
            print(json.dumps({"status":"incomplete","verdict":"not_a_safety_verdict"}))
            return 2
    if bool(args.clamav)!=bool(args.clamav_db):
        parser.error("--clamav and --clamav-db must be used together")
    if not args.paths:
        parser.error("choose files, --url-stdin or --scam-stdin")
    if bool(args.ai_research_model) != bool(args.model_sha256):
        parser.error('--ai-research-model and --model-sha256 must be used together')
    try:
        hashes = local_hashes(args.hash_list) if args.hash_list else {}
        clam = ClamAV(args.clamav,database=args.clamav_db) if args.clamav else None
        yara = YaraEngine.from_file(args.yara_rules) if args.yara_rules else None
        feed = (FeedStore(args.signed_feed_store).load() or FeedSnapshot()) if args.signed_feed_store else None
        model = demo_model() if args.ai_demo else None
        if args.ai_research_model:
            path=normal_path(args.ai_research_model)
            if file_stat(path).st_size>MODEL_LIMIT: raise ValueError("model too large")
            with path.open("rb") as file:
                model=ProfileModel.from_bytes(file.read(MODEL_LIMIT+1),args.model_sha256)
            if model.task!="malware-research": raise ValueError("not a malware research model")
        results = list(scan_paths(args.paths, hashes, clam, ai_model=model,yara=yara,signed_feed=feed))
        print(json.dumps(report(results), ensure_ascii=True, indent=2))
    except (OSError, ValueError, SkipFile) as exc:
        parser.error(str(exc))
    states = {r.state for r in results}
    if states & {"detected", "review", "test"}:
        return 1
    if not results or states & {"incomplete", "skipped", "unknown", "cancelled"}:
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
