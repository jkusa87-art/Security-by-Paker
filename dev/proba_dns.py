import json, random, socket, urllib.request, collections
from concurrent.futures import ThreadPoolExecutor
import dns.message, dns.query, dns.rcode, dns.rdatatype
raw=urllib.request.urlopen("https://hole.cert.pl/domains/v2/domains.json",timeout=60).read()
rows=json.loads(raw); print("wpisow",len(rows),"przyklad kluczy",list(rows[0]) if rows else None)
date=next(k for k in rows[0] if "insert" in k.lower()); name=next(k for k in rows[0] if "domain" in k.lower())
rows.sort(key=lambda r:r[date] or "",reverse=True); print("najnowszy",rows[0][date])
new=[r[name] for r in rows[:1500]]; random.seed(1); old=random.sample([r[name] for r in rows[1500:]],1500)
S={"google":"8.8.8.8","quad9":"9.9.9.9","dns4eu":"86.54.11.1","cloudflare_malware":"1.1.1.2"}
def ask(ip,n):
    for _ in range(3):
        try:
            r=dns.query.udp(dns.message.make_query(n,"A"),ip,timeout=4)
            if r.flags & 0x200: r=dns.query.tcp(dns.message.make_query(n,"A"),ip,timeout=4)
            return dns.rcode.to_text(r.rcode()),tuple(sorted(x.address for a in r.answer for x in a if x.rdtype==1)),bool(r.authority)
        except Exception as e: last=type(e).__name__
    return last,(),False
def run(label,names):
    with ThreadPoolExecutor(20) as p: g=list(p.map(lambda n:ask(S["google"],n),names))
    live=[n for n,a in zip(names,g) if a[0]=="NOERROR" and a[1]]
    print("\n==",label,"sprawdzono",len(names),"zyje",len(live))
    for k in ("quad9","dns4eu","cloudflare_malware"):
        with ThreadPoolExecutor(20) as p: r=list(p.map(lambda n:ask(S[k],n),live))
        ips=collections.Counter(x for a in r for x in a[1]); codes=collections.Counter(a[0] for a in r)
        blocked=sum(1 for a in r if a[0]=="NXDOMAIN" or (a[0]=="NOERROR" and not a[1]) or any(x.startswith(("0.0.0.0","51.15.69.11")) for x in a[1]))
        print(k,"zablokowane (NXDOMAIN/puste/0.0.0.0)",blocked,"kody",dict(codes),"najczestsze IP",ips.most_common(4))
run("najnowsze 1500",new); run("losowe starsze 1500",old)
for n in ("isitblocked.org","test.joindns4.eu","allegro.pl","olx.pl","ipko.pl","mbank.pl","gov.pl","pakersoft.com","inpost.pl"): print(n,{k:ask(v,n) for k,v in S.items()})
