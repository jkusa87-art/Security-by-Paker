"""One bounded official update in disposable CI storage; never bypass CDN."""
import os
from pathlib import Path
import sys
import tempfile
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.clam_update import update_database
from shared.clam_database import database_status
if __name__=="__main__":
    if os.name!="nt" or os.environ.get("GITHUB_ACTIONS")!="true":
        raise SystemExit("CI Windows only")
    engine=os.environ["PAKER_CI_CLAMSCAN"]
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["LOCALAPPDATA"]=tmp
        result=update_database(engine,timeout=600)
        print("FreshClam official live attempt:",result.state,flush=True)
        if result.exit_code is not None:
            print("FreshClam numeric exit code:",result.exit_code,flush=True)
        if result.state=="updated":
            status=database_status(result.database)
            print("Daily header version:",status.daily.version,flush=True)
        # CDN denial/timeouts are explicitly unverified, not evidence of success.
