"""Small synthetic regression corpus. Never downloads malware or user files."""
from pathlib import Path
import tempfile
import time
import sys
import json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from shared.scanner import scan_paths,summarize
from shared.scam import inspect_message

def main():
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp); ordinary=root/'ordinary'; ordinary.mkdir()
        flagged=root/'flagged'; flagged.mkdir()
        for i in range(160):
            name=ordinary/f'document-{i}.txt'
            name.write_text(('Ordinary synthetic invoice or note. ' * (256+(i%32)))+'\n',encoding='utf-8')
        for i in range(10):
            (flagged/f'invoice-{i}.pdf.exe').write_bytes(b'MZ synthetic harmless fixture')
        start=time.perf_counter()
        neutral=list(scan_paths([ordinary]))
        findings=list(scan_paths([flagged]))
        elapsed=time.perf_counter()-start
        assert len(neutral)==160 and all(r.state=='unknown' for r in neutral),summarize(neutral)
        assert len(findings)==10 and all(r.state=='review' for r in findings),summarize(findings)
        positive=[
            ('Hej wyślij mi pilnie kod BLIK zaraz oddam','blik_pressure'),
            ('Proszę zainstaluj AnyDesk, podaj kod dostępu','remote_access_request'),
            ('Invoice: new bank account. Transfer money now.','invoice_redirect')]
        negative=['Spotkajmy się jutro w parku','Your invoice is due next month','Kupiłem chleb i mleko','Thank you for the update']
        for msg,pattern in positive: assert pattern in inspect_message(msg)['patterns'],pattern
        for msg in negative: assert inspect_message(msg)['status']=='no_pattern',msg
        print(json.dumps({'corpus':'synthetic-only','ordinary_files':len(neutral),'ordinary_flagged':0,'review_fixtures':len(findings),
              'file_count':len(neutral)+len(findings),'seconds':round(elapsed,4),
              'files_per_second':round((len(neutral)+len(findings))/max(elapsed,.0001),1),
              'scam_positive':len(positive),'scam_negative':len(negative),'network':'none',
              'caveat':'Not real-world detection accuracy or endpoint throughput; ClamAV/YARA are separately tested.'}))
if __name__=='__main__':main()
