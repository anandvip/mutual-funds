# Sandbox comparison: rulebook v1.2.2 (baseline, lead-manager reading) vs v1.3 (longest-serving named manager; Proposal D option c).
# Reads copies of the 25 Dec 11 AM final inputs. Writes only into the sandbox folder.
import json, csv, datetime as dt, copy, os
HERE=os.path.dirname(os.path.abspath(__file__))
M=json.load(open(os.path.join(HERE,"inputs/2026-12-25-metrics.json")))
CI=json.load(open(os.path.join(HERE,"cat_index.json")))
W=M["watchlist"]; BASE={a["code"]:a for a in M["assessment"]}
MATCH=M["matched"]

# Manager lists as printed in daily/2026-12-25.md "Fund managers and factsheet sources".
# Quant co-manager dates re-verified from quant factsheet December 2026 edition (30 Nov figures);
# DSP co-manager date re-verified from AMFI SSD_12170. role: lead / co / overseas / assistant.
MGR={
"147844":[("Dhaval Gala","lead","2022-09-22")],
"120405":[("Sagar Gandhi","lead","2025-03-01")],
"120403":[("Aditya Khemani","lead","2023-11-09")],
"119364":[("Nitin Gosar","lead","2022-09-27")],
"118267":[("Vishal Mishra","lead","2021-06-26"),("Shobhit Tiwari","assistant","2026-09-16")],
"145678":[("Alok Singh","lead","2024-10-01"),("Nav Bhardwaj","co","2025-07-14")],
"119783":[("Tanmaya Desai","lead","2011-06-01")],
"147946":[("Manish Gunwani","lead","2023-01-28"),("Kirthi Jain","co","2023-06-05"),("Ritika Behera","co","2024-12-02"),("Gaurav Satra","co","2024-12-02")],
"119727":[("R. Srinivasan","lead","2009-05-01")],
"120381":[("Lalit Kumar","lead","2022-08-08"),("Sharmila D'Silva","overseas","2022-08-08")],
"120722":[("Vaibhav Dusad","lead","2022-08-08"),("Sharmila D'Silva","overseas","2022-08-08")],
"120826":[("Sandeep Tandon","lead","2025-02-03"),("Ankit Pande","co","2020-05-10"),("Sanjeev Sharma","co","2019-10-03"),("Varun Pattani","co","2025-02-03"),("Ayusha Kumbhat","co","2025-02-19"),("Sameer Kate","co","2025-03-06"),("Yug Tibrewal","co","2025-03-06")],
"120833":[("Sandeep Tandon","lead","2025-02-03"),("Ankit Pande","co","2020-05-10"),("Sanjeev Sharma","co","2022-06-02"),("Varun Pattani","co","2025-02-19"),("Ayusha Kumbhat","co","2025-02-19"),("Sameer Kate","co","2025-03-06"),("Yug Tibrewal","co","2025-03-06"),("Jignesh Shah","co","2026-02-20")],
"119732":[("Rohit Shimpi","lead","2024-06-01")],
"148595":[("Abhishek Singh","lead","2026-05-16"),("Kaivalya Nadkarni","co","2024-10-01")],
}
SHORT={"147844":"ABSL PSU Equity","120405":"Invesco India Infra","120403":"Invesco India Mid Cap","119364":"BOI Mfg & Infra","118267":"Canara Robeco Infra","145678":"BOI Small Cap","119783":"SBI Healthcare Opps","147946":"Bandhan Small Cap","119727":"SBI Focused","120381":"ICICI Pru Mid Cap","120722":"ICICI Pru Focused","120826":"Quant Large & Mid","120833":"Quant Infra","119732":"SBI PSU","148595":"DSP Value"}
DIRECT=dt.date(2013,1,2)
# Proposal D (c): multi-sector theme flags are lifted until Proposal C (valuation test) is adopted; true single-sector stays.
MULTI_SECTOR={"147844","120405","118267","120833","119732"}

def mdd_series(ix,k0=None):
    ks=[k for k in sorted(ix) if k0 is None or k>=k0]
    pk=None;pkd=None;m=0;info=(None,None)
    for k in ks:
        v=ix[k]
        if pk is None or v>pk: pk=v;pkd=k
        dd=v/pk-1
        if dd<m: m=dd;info=(pkd,k)
    return m,info
def episodes(ix,th=-0.10):
    ks=sorted(ix);pk=(ks[0],ix[ks[0]]);tr=None;eps=[]
    for k in ks:
        v=ix[k]
        if v>=pk[1]:
            if tr and tr[1]/pk[1]-1<=th: eps.append((pk[0],tr[0],round(tr[1]/pk[1]-1,4)))
            pk=(k,v);tr=None
        else:
            if tr is None or v<tr[1]: tr=(k,v)
    if tr and tr[1]/pk[1]-1<=th: eps.append((pk[0],tr[0],round(tr[1]/pk[1]-1,4),"open"))
    return eps
MON=["","Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
def ym(k): y,m=k.split("-"); return f"{MON[int(m)]} {y}"
def fall_label(cat,k0):
    """Name the 10%+ category fall inside the window: the episode that overlaps the window's worst fall."""
    ix=CI[cat]; cdd,(pk,tr)=mdd_series(ix,k0)
    if cdd>-0.10: return cdd, f"none (deepest category fall in window {cdd*100:+.1f}%)"
    best=None
    for e in episodes(ix):
        if e[1]>=k0 and e[0]<=tr:
            if best is None or e[2]<best[2]: best=e
    if best is None: return cdd, f"{ym(pk)} to {ym(tr)} ({cdd*100:+.1f}%)"
    lab=f"{ym(best[0])} to {ym(best[1])} ({best[2]*100:+.1f}%" + (", not yet back to its peak)" if len(best)>3 else ")")
    if best[0]<k0:
        # the episode began before the window: name the deepest fall that lies wholly inside the window
        ks=[k for k in sorted(ix) if k>=k0]
        eps=[e for e in episodes({k:ix[k] for k in ks})]
        if eps:
            e=min(eps,key=lambda e:e[2]); lab=f"{ym(e[0])} to {ym(e[1])} ({e[2]*100:+.1f}%" + (", not yet back to its peak)" if len(e)>3 else ")")
        else: lab=f"{ym(pk)} to {ym(tr)} ({cdd*100:+.1f}%)"
        lab+=f" [the {ym(best[0])} to {ym(best[1])} fall began before the window]"
    return cdd, lab

def pillarA(r,stressed):
    if not stressed: return "Unverified"
    dm=(r["mdd_full"]-r["mdd_peer_med"])*100; dw=(r["w12"]-r["w12_peer_med"])*100
    if dm>=0 and dw>=0: A="Strong"
    elif dm<-5 or dw<-5: A="Weak"
    else: A="Mixed"
    if r["uw_peer_med"] and r["uw_days"]>2*r["uw_peer_med"] and A!="Weak": A={"Strong":"Mixed","Mixed":"Weak"}[A]
    return A
SC={"Strong":2,"Mixed":1,"Weak":0,"Unverified":0}
TIERS=["Low","Medium","High"]

def tier_of(base,years,stressed,flags):
    t=TIERS.index(base); why=[f"pillars give {base}"]
    if years<5 and t>1: t=1; why.append(f"capped Medium: {years:.1f}y matched history")
    if not stressed and t>0: t=0; why.append("capped Low: never stress-tested")
    elif not stressed: why.append("never stress-tested (Low cap)")
    if flags and t>0: t-=1; why.append("stepped down: driver flag ("+"; ".join(flags)+")")
    elif flags: why.append("driver flag ("+"; ".join(flags)+") - already at floor")
    return TIERS[t],"; ".join(why)

rows=[]
for c in SHORT:
    b=BASE[c]; w=W[c]; cat=w["cat"]; last=dt.date.fromisoformat(w["last"])
    lead=[m for m in MGR[c] if m[1]=="lead"][0]
    # baseline check: matched.json start equals lead start (or Direct start)
    bstart=MATCH[c]["from"]
    longest=min(MGR[c],key=lambda m:m[2])
    vstart=max(dt.date.fromisoformat(longest[2]),DIRECT)
    # baseline
    bk0=bstart[:7]; bcdd,bfall=fall_label(cat,bk0)
    # v1.3
    vk0=vstart.isoformat()[:7]; vcdd,vfall=fall_label(cat,vk0)
    vstressed=vcdd<=-0.10
    vyrs=(last-vstart).days/365.25
    vA=pillarA(w,vstressed)
    vflags=[f for f in b["flags"] if not (c in MULTI_SECTOR and f.startswith("single"))]
    pil=[vA,b["B"],b["C"],b["D"]]; ns=pil.count("Strong"); nw=pil.count("Weak")
    vbase="High" if ns>=3 and nw==0 else ("Low" if nw>=2 else "Medium")
    vtier,vwhy=tier_of(vbase,vyrs,vstressed,vflags)
    vscore=sum(SC[x] for x in pil)
    rows.append(dict(code=c,fund=SHORT[c],cat=cat,last=w["last"],
        lead=lead[0],lead_from=lead[2],baseline_from=bstart,baseline_years=round(w["matched_years"],2),
        baseline_cat_dd=round(bcdd,4),baseline_fall=bfall,baseline_stressed=w["stressed"],baseline_A=b["A"],
        baseline_flags=b["flags"],baseline_base=b["base"],baseline_tier=b["tier"],baseline_tier_why=b["tier_why"],
        baseline_score=b["score"],baseline_rank=b["rank"],passes=b["passes"],marks=b["marks"],verdict=b["verdict"],ratio5=b["ratio5"],
        longest=longest[0],longest_role=longest[1],longest_from=longest[2],v13_from=vstart.isoformat(),v13_years=round(vyrs,2),
        v13_cat_dd=round(vcdd,4),v13_fall=vfall,v13_stressed=vstressed,v13_A=vA,v13_flags=vflags,v13_base=vbase,v13_tier=vtier,v13_tier_why=vwhy,v13_score=vscore,
        managers=MGR[c]))
# sanity: baseline stress recomputed equals stored
for r in rows:
    assert (r["baseline_cat_dd"]<=-0.10)==r["baseline_stressed"], r["fund"]
    assert r["baseline_from"]==max(r["lead_from"],"2013-01-02") or r["code"] in ("119783","119727"), (r["fund"],r["baseline_from"],r["lead_from"])
# ranks
def rank(key_score):
    s=sorted(rows,key=lambda x:(-x[key_score],-x["passes"],-(x["ratio5"] or 0)))
    for i,x in enumerate(s,1): x["v13_rank" if key_score=="v13_score" else "_chk"]=i
rank("v13_score"); rank("baseline_score")
for r in rows: assert r["_chk"]==r["baseline_rank"], r["fund"]
rows.sort(key=lambda x:x["baseline_rank"])
json.dump(rows,open(os.path.join(HERE,"comparison_v13.json"),"w"),indent=1,ensure_ascii=False)
with open(os.path.join(HERE,"comparison_v13.csv"),"w",newline="") as fh:
    cols=["baseline_rank","code","fund","baseline_from","lead","baseline_years","baseline_fall","baseline_A","baseline_flags","baseline_tier","v13_from","longest","longest_role","v13_years","v13_fall","v13_A","v13_flags","v13_tier","verdict","passes","v13_rank","baseline_score","v13_score"]
    wr=csv.writer(fh); wr.writerow(cols)
    for r in rows: wr.writerow(["; ".join(r[k]) if isinstance(r[k],list) else r[k] for k in cols])
for r in rows:
    ch = r["baseline_tier"]!=r["v13_tier"] or r["baseline_rank"]!=r["v13_rank"] or r["baseline_A"]!=r["v13_A"]
    print(("* " if ch else "  ")+f'{r["baseline_rank"]:>2} {r["fund"]:<22} base {r["baseline_from"]} {r["baseline_years"]:>5}y {r["baseline_A"]:<10} {r["baseline_tier"]:<6} | v13 {r["v13_from"]} {r["longest"]} ({r["longest_role"]}) {r["v13_years"]:>5}y {r["v13_A"]:<10} {r["v13_tier"]:<6} rank {r["v13_rank"]} score {r["baseline_score"]}->{r["v13_score"]}')
    print("      base fall:",r["baseline_fall"],"| v13 fall:",r["v13_fall"])
    print("      v13 why:",r["v13_tier_why"])
