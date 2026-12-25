# Rebuild category-median monthly index exactly as pillars_cut1225.py does, and save it.
import json,datetime as dt,statistics as st,collections,sys
CUT=dt.date(2026,12,25)
M=json.load(open("out.json")); F={f["code"]:f for f in M["funds"]}
def load(f):
    d=json.load(open(f))
    pts=sorted((dt.datetime.strptime(x["date"],"%d-%m-%Y").date(),float(x["nav"])) for x in d.get("data",[]) if float(x["nav"])>0)
    return [p for p in pts if p[0]<CUT]
def monthly(pts):
    me={}
    for d0,v in pts: me[(d0.year,d0.month)]=v
    ks=sorted(me); return {ks[i]:me[ks[i]]/me[ks[i-1]]-1 for i in range(1,len(ks))}
P={c:load(f"nav2/{c}.json") for c in F}
cats=collections.defaultdict(list)
for c,f in F.items(): cats[f["cat"]].append(c)
MR={c:monthly(P[c]) for c in F}
def catser(cat):
    allk=sorted(set(k for c in cats[cat] for k in MR[c])); s={}
    for k in allk:
        v=[MR[c][k] for c in cats[cat] if k in MR[c]]
        if len(v)>=3: s[k]=st.median(v)
    return s
def idx(ser):
    ks=sorted(ser); out={};v=1.0
    for k in ks: v*=1+ser[k]; out[k]=v
    return out
CI={cat:idx(catser(cat)) for cat in cats}
json.dump({k:{f"{a}-{b:02d}":v for (a,b),v in s.items()} for k,s in CI.items()},open("cat_index.json","w"))
print({k:len(v) for k,v in CI.items()})
