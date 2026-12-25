# Charts for the v1.3 sandbox study. Real figures from comparison_v13.json and cat_index.json only.
import json, os, datetime as dt
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
HERE=os.path.dirname(os.path.abspath(__file__))
R=json.load(open(os.path.join(HERE,"comparison_v13.json")))
CI=json.load(open(os.path.join(HERE,"cat_index.json")))
TIERCOL={"Low":"#C77C8A","Medium":"#E69F00","High":"#009E73"}
TL={"Low":0,"Medium":1,"High":2}

# ---------- Chart 1: tier shift ----------
fig,ax=plt.subplots(figsize=(12,7.2))
n=len(R)
for i,r in enumerate(R):
    y=n-1-i
    b,v=TL[r["baseline_tier"]],TL[r["v13_tier"]]
    changed=b!=v
    if changed:
        ax.annotate("",xy=(v-0.06 if v>b else v+0.06,y),xytext=(b+0.06 if v>b else b-0.06,y),arrowprops=dict(arrowstyle="-|>",lw=2.2,color="#333333"))
    ax.scatter([b],[y],s=170,facecolor="white",edgecolor=TIERCOL[r["baseline_tier"]],linewidth=2.5,zorder=3)
    ax.scatter([v],[y],s=170,color=TIERCOL[r["v13_tier"]],edgecolor="#333333" if changed else TIERCOL[r["v13_tier"]],linewidth=1.2,zorder=4,marker="o" if not changed else "D")
    yrs=f'{r["baseline_years"]:.2f}y' if r["baseline_from"]==r["v13_from"] else f'{r["baseline_years"]:.2f}y → {r["v13_years"]:.2f}y'
    ax.text(2.45,y,yrs,va="center",fontsize=9.5,color="#1d2330" if r["baseline_from"]!=r["v13_from"] else "#5d6678",fontweight="bold" if r["baseline_from"]!=r["v13_from"] else "normal")
    if r["baseline_rank"]!=r["v13_rank"]:
        ax.text(3.25,y,f'rank #{r["baseline_rank"]} → #{r["v13_rank"]}',va="center",fontsize=9.5,color="#D55E00",fontweight="bold")
ax.set_yticks(range(n)); ax.set_yticklabels([f'#{r["baseline_rank"]}  {r["fund"]}' for r in R][::-1],fontsize=10)
ax.set_xticks([0,1,2]); ax.set_xticklabels(["Low","Medium","High"],fontsize=11)
ax.set_xlim(-0.4,3.9); ax.set_ylim(-0.7,n+0.4)
ax.text(2.45,n-0.45,"Matched-mandate years\n(baseline → v1.3)",fontsize=9.5,color="#5d6678",va="center")
ax.grid(axis="x",color="#e3e6ec"); ax.set_axisbelow(True)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
leg=[Line2D([],[],marker="o",ls="",markerfacecolor="white",markeredgecolor="#333",markersize=11,markeredgewidth=2,label="Baseline v1.2.2 tier (hollow)"),
     Line2D([],[],marker="D",ls="",color="#555",markersize=10,label="v1.3 tier, where it moved (filled diamond)"),
     Line2D([],[],marker="o",ls="",color="#999",markersize=10,label="v1.3 tier, unchanged (filled circle, on top of hollow)")]
ax.legend(handles=leg,loc="lower left",bbox_to_anchor=(0.0,-0.16),ncol=3,frameon=False,fontsize=9.5)
ax.set_title("Confidence tier: baseline v1.2.2 vs v1.3 sandbox — 25 Dec 2026, 11 AM final data",fontsize=13,loc="left",fontweight="bold")
fig.text(0.01,0.005,"Research only, not investment advice. Tiers never change rank; the rank moves shown come from DSP Value's Tail Protection changing from Unverified to Strong.",fontsize=8.5,color="#5d6678")
plt.tight_layout(rect=(0,0.03,1,1))
fig.savefig(os.path.join(HERE,"tier-shift-v13.png"),dpi=150)
plt.close(fig)

# ---------- Chart 2: matched-mandate timeline ----------
def episodes(ix,th=-0.10):
    ks=sorted(ix);pk=(ks[0],ix[ks[0]]);tr=None;eps=[]
    for k in ks:
        v=ix[k]
        if v>=pk[1]:
            if tr and tr[1]/pk[1]-1<=th: eps.append((pk[0],tr[0]))
            pk=(k,v);tr=None
        else:
            if tr is None or v<tr[1]: tr=(k,v)
    if tr and tr[1]/pk[1]-1<=th: eps.append((pk[0],tr[0]))
    return eps
def kd(k,end=False):
    y,m=map(int,k.split("-"))
    return dt.date(y,m,28 if end else 1)
X0=dt.date(2013,1,1); X1=dt.date(2027,1,31)
fig,ax=plt.subplots(figsize=(13,8))
for i,r in enumerate(R):
    y=n-1-i
    for (p,t) in episodes(CI[r["cat"]]):
        if kd(t,True)<X0: continue
        ax.barh(y, (kd(t,True)-max(kd(p),X0)).days, left=max(kd(p),X0), height=0.62, color="#d9dde5", zorder=1)
    b=dt.date.fromisoformat(r["baseline_from"]); v=dt.date.fromisoformat(r["v13_from"])
    lead=max(dt.date.fromisoformat(r["lead_from"]),dt.date(2013,1,2))
    ax.plot([b,X1],[y,y],color="#0072B2",lw=3,zorder=2,solid_capstyle="butt")
    if v<b:
        ax.plot([v,b],[y,y],color="#D55E00",lw=3,zorder=2)
    ax.scatter([lead],[y],marker="|",s=420,color="#0072B2",linewidth=3,zorder=3)
    longest=dt.date.fromisoformat(r["longest_from"])
    if longest<dt.date(2013,1,2):
        ax.annotate(f'{r["longest"]} from {r["longest_from"][:4]} (before Direct plans)',xy=(X0,y),xytext=(X0+dt.timedelta(days=60),y+0.0),fontsize=8,color="#5d6678",va="center",bbox=dict(facecolor="white",edgecolor="none",alpha=0.85,pad=1))
    ax.scatter([v],[y],marker="D",s=70,color="#D55E00" if v<b else "#0072B2",edgecolor="white",zorder=4)
    if v<b:
        ax.text(v,y+0.36,f'{r["longest"]} ({r["longest_role"]}) {v.strftime("%b %Y")}',fontsize=8,color="#D55E00",ha="left")
ax.set_yticks(range(n)); ax.set_yticklabels([f'#{r["baseline_rank"]}  {r["fund"]}' for r in R][::-1],fontsize=10)
ax.set_xlim(X0,X1); ax.set_ylim(-0.7,n-0.3)
ax.set_xticks([dt.date(y,1,1) for y in range(2013,2028)]); ax.set_xticklabels([str(y) for y in range(2013,2028)],fontsize=9)
ax.grid(axis="x",color="#eef0f4"); ax.set_axisbelow(True)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
leg=[Patch(color="#d9dde5",label="Fund's category fall of 10%+ (peak month to trough month)"),
     Line2D([],[],color="#0072B2",lw=3,label="Baseline window (lead manager start, v1.2.2)"),
     Line2D([],[],color="#D55E00",lw=3,label="Extra history counted under v1.3 (longest-serving named manager)"),
     Line2D([],[],marker="D",ls="",color="#D55E00",markersize=8,label="v1.3 matched-mandate start"),
     Line2D([],[],marker="|",ls="",color="#0072B2",markersize=14,markeredgewidth=3,label="Lead manager start")]
ax.legend(handles=leg,loc="lower left",bbox_to_anchor=(0.0,-0.17),ncol=2,frameon=False,fontsize=9.5)
ax.set_title("Matched-mandate window vs category falls of 10%+ — baseline v1.2.2 vs v1.3",fontsize=13,loc="left",fontweight="bold")
fig.text(0.01,0.005,"Research only, not investment advice. Category = the fund's SEBI category median index built from the 25 Dec run's NAV files (Direct plans, from Jan 2013).",fontsize=8.5,color="#5d6678")
plt.tight_layout(rect=(0,0.03,1,1))
fig.savefig(os.path.join(HERE,"mandate-timeline-v13.png"),dpi=150)
plt.close(fig)

# ---------- Chart 3: driver flags ----------
fig,ax=plt.subplots(figsize=(12,6.2))
def ftype(c,flags):
    if not flags: return 0
    if any(f.startswith("governance") for f in flags): return 3
    if c=="119783": return 2
    return 1
labs={0:"No red flag",1:"Multi-sector theme flag",2:"Single-sector flag (pharma)",3:"Governance flag (+ theme for Quant Infra)"}
cols={0:"#cfd5df",1:"#E69F00",2:"#CC79A7",3:"#7a4450"}
for i,r in enumerate(R):
    y=n-1-i
    fb=ftype(r["code"],r["baseline_flags"]); fv=ftype(r["code"],r["v13_flags"])
    ax.barh(y+0.19,1,height=0.36,color=cols[fb],left=0)
    ax.barh(y-0.19,1,height=0.36,color=cols[fv],left=1.15)
    ax.text(0.5,y+0.19,"v1.2.2",ha="center",va="center",fontsize=7.5,color="white" if fb else "#333")
    ax.text(1.65,y-0.19,"v1.3",ha="center",va="center",fontsize=7.5,color="white" if fv else "#333")
    note=""
    if fb!=fv: note=f'theme flag lifted: tier {r["baseline_tier"]} → {r["v13_tier"]}'
    elif fb==1 or (fb==3 and r["code"]=="120833"): note="theme part lifted; governance flag stays" if fb==3 else "flag lifted; tier unchanged (already Low)"
    if note: ax.text(2.3,y,note,va="center",fontsize=9,color="#D55E00" if fb!=fv else "#5d6678",fontweight="bold" if fb!=fv else "normal")
ax.set_yticks(range(n)); ax.set_yticklabels([f'#{r["baseline_rank"]}  {r["fund"]}' for r in R][::-1],fontsize=10)
ax.set_xticks([]); ax.set_xlim(0,4.3); ax.set_ylim(-0.7,n-0.3)
for s in ["top","right","left","bottom"]: ax.spines[s].set_visible(False)
ax.legend(handles=[Patch(color=cols[k],label=labs[k]) for k in [0,1,2,3]],loc="lower left",bbox_to_anchor=(0.0,-0.13),ncol=4,frameon=False,fontsize=9)
ax.set_title("Driver-map red flags: baseline v1.2.2 vs v1.3 (Proposal D, option c)",fontsize=13,loc="left",fontweight="bold")
fig.text(0.01,0.005,"Research only, not investment advice. Under v1.3 a multi-sector theme is flagged only if also stretched on valuation; the valuation test (Proposal C) is still open.",fontsize=8.5,color="#5d6678")
plt.tight_layout(rect=(0,0.02,1,1))
fig.savefig(os.path.join(HERE,"driver-flags-v13.png"),dpi=150)
plt.close(fig)
print("ok")
