import sys, re, json, subprocess, html
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
def fetch(u):
    r=subprocess.run(["curl","-sL","--max-time","30","--compressed","-A",UA,"-w","\n%{http_code} %{url_effective}",u],capture_output=True)
    t=r.stdout.decode("utf-8","replace"); body,_,tail=t.rpartition("\n"); return body,tail
class P(HTMLParser):
    def __init__(s,base):
        super().__init__(); s.base=base; s.stack=[]; s.title="";s.h={"h1":[],"h2":[],"h3":[]}; s.links=[]; s.tels=[]; s.cur=None; s.buf=""; s.meta={}; s.ld=[]; s.inld=False; s.region="body"; s.btn=[]; s.forms=0; s.skip=0; s.text=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if t in("script","style","noscript","svg"):
            s.skip+=1
            if t=="script" and "ld+json" in (a.get("type") or ""): s.inld=True; s.ldb=""
        if t in("header","nav","footer"): s.stack.append(t)
        if t=="meta":
            n=a.get("name") or a.get("property")
            if n in("description","robots","og:site_name","generator"): s.meta[n]=a.get("content")
        if t=="form": s.forms+=1
        if t in("title","h1","h2","h3","a","button"):
            s.cur=(t,a,s.stack[-1] if s.stack else "body"); s.buf=""
    def handle_endtag(s,t):
        if t in("script","style","noscript","svg"):
            s.skip=max(0,s.skip-1)
            if s.inld and t=="script": s.inld=False; s.ld.append(s.ldb)
        if t in("header","nav","footer") and s.stack and s.stack[-1]==t: s.stack.pop()
        if s.cur and s.cur[0]==t:
            tx=re.sub(r"\s+"," ",s.buf).strip(); tg,a,reg=s.cur
            if tg=="title" and not s.title: s.title=tx
            elif tg in s.h: s.h[tg].append(tx)
            elif tg=="a":
                h=a.get("href") or ""
                if h.startswith("tel:"): s.tels.append((reg,h[4:],tx))
                elif h and not h.startswith(("#","mailto:","javascript")):
                    s.links.append((reg,urljoin(s.base,h),tx))
                c=(a.get("class") or "").lower()
                if re.search(r"btn|button|cta",c) and tx: s.btn.append((reg,tx,h[:80]))
            elif tg=="button" and tx: s.btn.append((reg,tx,"<button>"))
            s.cur=None
    def handle_data(s,d):
        if s.inld: s.ldb+=d
        if s.cur: s.buf+=d
        if not s.skip: s.text.append(d)
def ldtypes(blobs):
    out=set()
    def w(o):
        if isinstance(o,dict):
            t=o.get("@type")
            if t: out.update(t if isinstance(t,list) else [t])
            for v in o.values(): w(v)
        elif isinstance(o,list):
            for v in o: w(v)
    for b in blobs:
        try: w(json.loads(b))
        except Exception: out.add("(unparseable)")
    return sorted(out)
def run(u):
    body,tail=fetch(u); p=P(u)
    try: p.feed(body)
    except Exception as e: print("PARSE ERR",e)
    host=urlparse(u).netloc.replace("www.","")
    txt=re.sub(r"\s+"," "," ".join(p.text))
    print("=== ",u); print("status/final:",tail, "| html bytes:",len(body), "| words:",len(txt.split()))
    print("TITLE:",p.title, f"({len(p.title)} chars)"); print("META:",p.meta)
    print("H1:",p.h["h1"]); print("H2:",p.h["h2"][:40]); print("H3 count:",len(p.h["h3"]), p.h["h3"][:15])
    print("SCHEMA:",ldtypes(p.ld)); print("FORMS:",p.forms)
    from collections import Counter
    print("TEL count:",len(p.tels),"by region:",dict(Counter(r for r,_,_ in p.tels)),"numbers:",dict(Counter(re.sub(r"\D","",n)[-10:] for _,n,_ in p.tels)))
    print("phone-pattern in text:",len(re.findall(r"\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}",txt)))
    print("BUTTONS:",[ (r,t) for r,t,h in dict.fromkeys(p.btn)][:40])
    kw={}
    for k in ["licensed","insured","licen[cs]e ?(?:#|no\\.?|number)? ?:? ?\\d{4,}","104\\.0\\d+","IDFPR","Roofing License","warranty","guarantee","years","since \\d{4}","financing","free estimate","free inspection","reviews","testimonial","BBB","GAF","CertainTeed","Owens Corning","emergency","24/7","permit","hail","storm","wind","insurance claim","insurance","ice dam","tarp","McLean County","Bloomington","Normal","Clinton","Pontiac","Hudson","Champaign","Peoria","family","veteran"]:
        m=re.findall(k,txt,flags=re.I)
        if m: kw[k]=len(m)
    print("TRUST KEYWORDS:",kw)
    for m in re.finditer(r"[^.]{0,60}(licen[cs]e ?(?:#|no\.?|number)? ?:? ?\d{4,}|since \d{4}|\d+\+? years|\d[\d,]*\+? (?:5-star |five-star )?reviews)[^.]{0,40}",txt,flags=re.I):
        print("  snip:",m.group(0).strip()[:140])
    seen={}
    for reg,h,tx in p.links:
        pu=urlparse(h)
        if pu.netloc.replace("www.","")==host:
            k=pu.path or "/"
            seen.setdefault(k,(reg,tx))
    print("INTERNAL LINKS:",len(seen))
    for k in sorted(seen): print("  ",seen[k][0][:1],k,"|",seen[k][1][:50])
for u in sys.argv[1:]: run(u)
