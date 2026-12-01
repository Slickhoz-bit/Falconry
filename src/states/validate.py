import json,sys,re
p=sys.argv[1];errs=[];warn=[]
try:d=json.load(open(p))
except Exception as e:print("ERROR: not valid JSON:",e);sys.exit(1)
for k in ["state","name","program","agency","agency_url","rules_cite","rules_url","exam","summary","cards","unverified"]:
    if k not in d:errs.append("missing top-level key: "+k)
if not re.fullmatch(r"[A-Z]{2}",str(d.get("state",""))):errs.append("state must be 2 capital letters")
ex=d.get("exam",{})
for k in ["questions","pass_pct","minutes","format","fee_usd","study_url","notes","src"]:
    if k not in ex:errs.append("exam missing key: "+k)
for k in ["questions","pass_pct","minutes"]:
    v=ex.get(k)
    if v is not None and not isinstance(v,int):errs.append(f"exam.{k} must be an integer or null")
cards=d.get("cards",[]);seen=set()
for i,c in enumerate(cards):
    t=f"card {i+1}"
    for k in ["cat","q","a","d","why","ref","src","conf"]:
        if k not in c:errs.append(f"{t}: missing {k}")
    if c.get("cat") not in ["LAW","BIRDS","PHYS","BEH","EQ","TRAIN","HEALTH"]:errs.append(f"{t}: bad cat")
    if c.get("conf") not in ["H","M"]:errs.append(f"{t}: conf must be H or M")
    q=str(c.get("q","")).strip()
    if len(q)<10:errs.append(f"{t}: question too short")
    if q.lower() in seen:errs.append(f"{t}: duplicate question")
    seen.add(q.lower())
    dd=c.get("d")
    if not isinstance(dd,list) or len(dd)!=3 or not all(isinstance(x,str) and x.strip() for x in dd):errs.append(f"{t}: d must be 3 non-empty strings")
    else:
        if c.get("a") in dd:errs.append(f"{t}: right answer repeated in d")
        if len(set(dd))<3:errs.append(f"{t}: duplicate wrong answers")
        if any(re.search(r"all of the above|none of the above",x,re.I) for x in dd+[c.get("a","")]):errs.append(f"{t}: no all/none of the above")
        la=len(c.get("a",""));ld=sum(len(x) for x in dd)/3
        if la>2.2*ld+20:warn.append(f"{t}: right answer much longer than wrong ones (a length cue)")
    if not str(c.get("src","")).startswith("http"):errs.append(f"{t}: src must be a URL")
    if "exp" in c and not re.fullmatch(r"\d{4}-\d{2}-\d{2}",str(c["exp"])):errs.append(f"{t}: exp must be an ISO date YYYY-MM-DD")
    if len(str(c.get("a","")))>220:warn.append(f"{t}: answer over 220 chars; shorten")
if d.get("program") and len(cards)<40:warn.append(f"only {len(cards)} cards; aim for 80-100 if the rules support it (explain gaps in 'unverified')")
print(f"{p}: {len(cards)} cards, {len(errs)} errors, {len(warn)} warnings")
for e in errs:print("ERROR:",e)
for w in warn[:40]:print("WARN:",w)
sys.exit(1 if errs else 0)
