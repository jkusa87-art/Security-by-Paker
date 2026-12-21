import json
import shutil
import subprocess
import unittest
from pathlib import Path
from shared.scam import inspect_message
from test_scam import CASES

@unittest.skipUnless(shutil.which("node"),"Node required for web parity test")
class WebParity(unittest.TestCase):
    def test_python_node_parity(self):
        path=Path(__file__).resolve().parents[1]/"web/scam.js"
        code="const fs=require('node:fs');const m=require(process.argv[1]);const a=JSON.parse(fs.readFileSync(0,'utf8'));process.stdout.write(JSON.stringify(a.map(m.inspect)));"
        messages=[x[0] for x in CASES]
        p=subprocess.run(["node","-e",code,str(path)],input=json.dumps(messages),capture_output=True,text=True,timeout=10)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),[inspect_message(t) for t in messages])
