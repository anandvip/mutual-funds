# How the fat-tail mutual-fund study was built

*A 40-day narrative record (17 Nov – 26 Dec 2026) for `mf.vipulanand.in`. Lead researcher: Vipul Anand, farmer researcher, with the research and docs team. Research only, not investment advice · tendencies, not predictions.*

> **The North Star (never changes):** Find direct-plan growth equity funds that can multiply capital through rare big winning years, without ever taking a loss that knocks us out. Every rule change must serve this sentence.

---

## Layer 1 · The 30-Second Overview

Over 40 days, one question—how to find equity funds capable of rare big winning years without taking a knock-out loss—grew from a short video into a tested rulebook, 15 tracked funds, and a simpler way to read daily numbers.

**Key turning points:**
- **17 Nov:** 4 peer-relative marks, pass 3 of 4 (181 funds screened, 10 on Day-1 watchlist)
- **18–19 Nov:** Full direct-plan history, survival gate, Rulebook v1.0, method freeze, and two-view split
- **20 Nov:** Sandbox-before-live governance rule
- **2–5 Dec:** Live Nifty line (1.280) and ±0.01 Thermostat Deadband (v1.2 → v1.2.2)
- **8–10 Dec:** First drops (SBI PSU, ICICI Pru Mid Cap) under the 3-week Cooling-Off Bench
- **15–17 Dec:** 4-week handoffs, Quant governance hold, and 30-day Cover Document
- **23–25 Dec:** Stage 2/3, 3-Layer Progressive Disclosure redesign, and v1.3 sandbox

---

## Layer 2 · The Turning Points (What Changed & Why)

### 17 Nov · The spark, the North Star, and four relative marks
Started from a [YouTube Short on power laws and fat tails](https://youtube.com/shorts/BcA8gDbOjkE) (*Innings-Winning Sixes*). Fixed cut-offs failed a 408-fund backtest (8% too strict or 97% too loose), so Vipul Anand chose four peer-relative marks—**Skew**, **Tail ratio**, **Capture**, and **Ulcer Index**—passing on 3 of 4 (150 of 408 in backtest) as a first sieve, never a "buy" signal. Day 1 screened 181 direct-plan growth equity funds with ≥5 years of history on ₹10 lakh of study capital.  
*See it:* [Live Rulebook](https://mf.vipulanand.in/method/rulebook/) · [25 Dec 4-mark screen](https://mf.vipulanand.in/cards/2026-12-25/#vault)

### 18–19 Nov · Full history, the survival gate, and the two-view split
Switching to full direct-plan history (v1.1) widened SBI PSU's worst fall from −24.1% to −47.1% and dropped it to 2/4. Rulebook v1.0 added the survival gate, unproven-stress rule (10%+ category fall), four ranking pillars (A–D), confidence tiers (High, Medium, Low), and Driver Maps. On 19 Nov, Vipul froze the method, paired verdict and confidence together, split full fund history from current manager tenure side by side (never mixed), dropped recovery time as noise, and added *Growth vs loss* and *Big years* to show the **cost of capital growth**.  
*See it:* [Two-view table](https://mf.vipulanand.in/reports/daily/2026-12-25/#wtu-verdicts-confidence-and-the-two-views-side-by-side) · [Growth vs loss](https://mf.vipulanand.in/reports/daily/2026-12-25/#wtu-growth-vs-loss) · [Big years](https://mf.vipulanand.in/reports/daily/2026-12-25/#wtu-big-years)

### 20 Nov · Sandbox before live
Every new rule must be clash-checked, sandboxed side by side, and explained before entering live runs. Proposal D (broad theme vs single-sector concentration) was raised the same day.  
*See it:* [25 Dec v1.3 sandbox study](https://mf.vipulanand.in/rules-sandbox/2026-12-25-v1.3/)

### 2–5 Dec · The live Nifty line and the ±0.01 Thermostat Deadband
Rulebook v1.2 (2 Dec) replaced the fixed 1.25 tail-ratio line with the live Nifty 50 proxy line (**1.280**), added the **±0.01 Thermostat Deadband** ("on the line"), and added Martin and Omega shadow columns. On 3 Dec, BOI Small Cap moved 4/4→3/4 and ICICI Pru Mid Cap moved 3/4→2/4 because the line moved. v1.2.1 (3 Dec) locked one common line and added Invesco India Mid Cap on its own clock. v1.2.2 (5 Dec) added the ±0.01 deadband to mark 1 skew.  
*See it:* [3 Dec card](https://mf.vipulanand.in/cards/2026-12-03/) · [5 Dec card](https://mf.vipulanand.in/cards/2026-12-05/) · [25 Dec 4-mark table](https://mf.vipulanand.in/reports/daily/2026-12-25/#wtu-fat-tail-marks-v1-2-pass-3-of-4) · [Shadow columns](https://mf.vipulanand.in/reports/daily/2026-12-25/#wtu-shadow-columns)

### 8–10 Dec · The first drops and the Cooling-Off Bench
On 8 Dec, SBI PSU and ICICI Pru Mid Cap were dropped at 2/4 under the pre-set 3-week *Cooling-Off Bench / Yellow Card* rule ("Drop it, as the rule says"). "Why we do this" began on 9 Dec. On 9–10 Dec, ABSL PSU Equity, Invesco India Infra, SBI Healthcare, and ICICI Pru Focused (4/4 on all 15 runs) cleared their 3-week reviews.  
*See it:* [8 Dec drop decisions](https://mf.vipulanand.in/cards/2026-12-08/#dropdecisions)

### 15–17 Dec · Four-week handoffs, Quant governance hold, and Cover Document
Ten funds completed 4 weeks at 3/4 or better across 15–17 Dec (6 on 15 Dec, 3 on 16 Dec, ICICI Pru Focused on 17 Dec at 4/4 on all 19 runs). Both Quant funds also completed 4 weeks on 15 Dec but remain on a **governance hold** over an open SEBI matter. "What to understand here" panels began 15 Dec, and the 30-day Cover Document was published 17 Dec.  
*See it:* [15 Dec handoffs](https://mf.vipulanand.in/cards/2026-12-15/#handoff) · [16 Dec handoffs](https://mf.vipulanand.in/cards/2026-12-16/#handoff) · [Cover Document](https://mf.vipulanand.in/research/cover/)

### 23–25 Dec · Stage 2, the 3-Layer Redesign, and the v1.3 Sandbox
Stage 2 (Top 5 by March close) and Stage 3 (Top 3 after new FY) opened 23 Dec. On 24 Dec, Invesco India Mid Cap cleared its 3-week review (3/4 on all 14 runs toward 31 Dec readiness); the 3-Layer Progressive Disclosure format, Quiet-Day Protocol (*Weather vs. Climate*), and permanent bottom-left caution badge were adopted; and v1.3 (Question A(b) and Proposal D(c)) was adopted. On 25 Dec, the v1.3 sandbox moved 4 funds up a confidence tier with 0 verdict or past-decision changes, while flagging three open tensions before live switchover.  
*See it:* [24 Dec card](https://mf.vipulanand.in/cards/2026-12-24/) · [25 Dec card](https://mf.vipulanand.in/cards/2026-12-25/) · [v1.3 sandbox](https://mf.vipulanand.in/rules-sandbox/2026-12-25-v1.3/) · [v1.3 method note](https://mf.vipulanand.in/method/narrative/v1.3/)

### 25 Dec · The Retail Edge and Regulatory Alignment
Institutions hold moats in execution speed and costly data feeds; patient human research retains its edge in designing survival parameters, mapping macro/policy/flow drivers, and navigating qualitative ambiguity. SEBI's verified Skin-in-the-Game circulars reinforce the Manager-NAV thesis:
- [SEBI/HO/IMD/IMD-PoD-1/P/CIR/2025/36 (21 Mar 2025)](https://www.sebi.gov.in/sebi_data/attachdocs/mar-2025/1742554454369.pdf): designated employees earning above ₹25 lakh invest 10%–22.5% of net gross CTC in units of overseen schemes (3-year lock-in), with quarterly aggregate disclosure on stock-exchange websites within 15 calendar days of quarter-end.
- [SEBI/HO/IMD/IMD-IDOF5/P/CIR/2021/624 (2 Sep 2021)](https://www.sebi.gov.in/sebi_data/attachdocs/sep-2021/1630644504080.pdf): AMCs hold 0.03%–0.13% of AUM per scheme by Risk-o-Meter risk value.

---

## How the Daily Report Tables Are Organised

Full daily reports pin the `#` and `Fund` columns on the left (`position: sticky`) so fund names never scroll out of view on a phone, while daily cards fold the same four tables into the Audit Vault:

1. **NAV Ledger** — AMFI prices, NAV dates, and T+1 lag flags ([25 Dec card](https://mf.vipulanand.in/cards/2026-12-25/#vault))
2. **Fat-Tail Marks (4-Mark Screen)** — Skew, Tail ratio vs live line 1.280 (and fixed 1.25), Capture, Ulcer, and deadband status ([25 Dec report](https://mf.vipulanand.in/reports/daily/2026-12-25/#wtu-fat-tail-marks-v1-2-pass-3-of-4))
3. **Verdicts, Confidence & Two Views Side by Side** — Manager name, paired Verdict · Confidence, on-the-line range, full history beside current manager tenure, Top-2 share, one-line reason ([25 Dec report](https://mf.vipulanand.in/reports/daily/2026-12-25/#wtu-verdicts-confidence-and-the-two-views-side-by-side))
4. **Pillar Scores (A–D)** — Tail protection, Rolling consistency, Convexity, Structural stability, matched-history start ([25 Dec card](https://mf.vipulanand.in/cards/2026-12-25/#vault))

**Sample row decoded (25 Dec 2026, Day 39):**  
`#9 | SBI Focused (119727) | R. Srinivasan (May 2009) | Watch · Medium | 3/4 | mark 2 +0.010 (buffer held) | +15.4%/yr · −32.7% · 0.35 | 14.0y* · +15.4% · −32.7% | Top-2: 70%`  
Rank #9 comes from pillar score; R. Srinivasan has run the entire 14.0-year direct-plan history so both views match; mark 2 (+0.010) sits inside the ±0.01 Thermostat Deadband and holds its prior pass; 70% of 5-year growth came from its two biggest calendar years (*Innings-Winning Sixes*).

---

## Layer 3 · Audit Vault (Open Decisions & Credits)

**Open decisions waiting on Vipul Anand:**
1. Proposal C (the valuation test) — controls v1.3's broad-theme flag and Canara Robeco Infra's provisional High tier.
2. The Quant governance hold (both Quant funds completed 4 weeks on 15 Dec).
3. Switching live daily runs from v1.2.2 to v1.3 (still waiting on 26 Dec: whether to switch the daily runs to v1.3).
4. Stage 2 shortlist rules (Top 5 by March close, including Low-confidence eligibility, PSU+Infra theme grouping, and the DSP Value co-manager precedent).
5. The v1.3.1 candidate (waits for a second sandbox run).
6. Manager definition alignment (Lead Tenure vs Team Continuity), Proposal B, and written rationale for A(b) and D(c).
7. Adding quarterly SEBI Skin-in-the-Game disclosures to Driver Maps, and continuing weekly Monday presentation iterations.
8. Whether to sandbox-test Stage 2 rules 1–5, and whether to run a three-way sandbox (v1.2.2, v1.3, v1.3.1).
9. Whether to say yes to the 9-point report format list, and which verdict labels the shared brief should use.
10. Whether the morning run should update the living learnings document daily, and whether to trim it to 10–15 active lessons.

**Credits:** Lead researcher Vipul Anand (farmer researcher), with the research and docs team.  
*Research only, not investment advice · tendencies, not predictions.*

---

## Continued narrative (24–26 Dec 2026): from scoring to learning

Research only. Never buy/sell advice. Public fund data only.

This part picks up on Christmas Eve and runs to Saturday 26 Dec 2026 (Day 40). It records what was built, what was questioned, and how the thinking matured, so every person and tool working on the study starts from the same understanding.

### 1. What happened, day by day

**Thu 24 Dec (Christmas Eve)**
- Vipul labelled rulebook v1.3 "adopted" on the rulebook page at 10:49 AM IST. Question A: a fund's matched-mandate history starts with the longest-serving manager still named on the fund. Proposal D: a multi-sector theme counts as single-sector concentration only if it is also valuation-stretched.
- The daily runs kept scoring on v1.2.2, because the 20 Nov rule says a new rule must be sandbox-tested before it goes live.
- Invesco India Mid Cap passed its 3-week drop review at 3/4.

**Fri 25 Dec (Christmas, markets shut)**
- Panel fix: three "What to understand here" panels were skipped by the publisher because their headings carried bold markers. The headings were cleaned, and the morning run now checks for this before saving.
- Stage 2 rules drafted: to sieve a Top 5 by 31 Mar 2027 (Stage 3, a Top 3, follows after the financial year closes), six rules were proposed. They are an entry door, a governance gate, probation for funds passing on thin margins, a proven-manager gate, one fund per theme, and an overlap check. They are untested proposals.
- The v1.3 sandbox: v1.3 was run against v1.2.2 on the same data. Four confidence tiers moved up (ABSL PSU, Invesco Infra and DSP Value from Low to Medium; Canara Robeco Infra from Medium to High), and four ranks shuffled. No mark, pass count or verdict changed, and replaying the 8 Dec drops and the 3- and 4-week clocks gave the same outcomes. The tier count was corrected after a recount: Low 4, Medium 10, High 1.
- A partner tool wrote a v1.3.1 candidate. It was reviewed and some catches were valid, such as the DSP Value anomaly and the split definition of a manager. Three changes were untested and clash with existing rules. It is not adopted.
- This narrative page was created, with the YouTube Short that started the study.

**Sat 26 Dec (Day 40, markets shut)**
- The daily report showed zero changes. Fourteen funds were on their Thu 24 Dec NAV, and DSP Value was late on 23 Dec. SBI Healthcare Opportunities held its all-time high NAV. Invesco India Mid Cap reaches 4-week handoff readiness on Thu 31 Dec.
- Vipul then took the study apart from the reader's chair. That conversation is the heart of this section.

### 2. The conversation of 26 Dec, step by step

1. **Reading a table.** Vipul asked which column headings he was looking at, then how to eyeball them. His eye subtracted the worst fall from the yearly growth (CAGR) and read the result as money evaporating.
2. **Two clocks.** CAGR repeats every year and compounds. The worst fall happens once and is temporary unless you sell at the bottom. Subtracting them mixes two different clocks.
3. **The sharper version of his instinct.** Divide instead of subtract: yearly growth ÷ worst fall. That number has a name, the Calmar ratio. Over the same 5 years: Invesco India Mid Cap 21.0 ÷ 20.1 = 1.04, ABSL PSU Equity 24.0 ÷ 26.8 = 0.90, Invesco India Infra 16.8 ÷ 26.6 = 0.63.
4. **"So it's a construct, a thought. What is the reality?"** Every ratio is a lens over one real thing, the daily NAV published by AMFI. The second reality is the rupees in the account on the day of selling. No lens shows the future.
5. **"Then is choosing a waste of time? Does each fund have a nature?"** Yes, each has one. Its mandate decides what moves it: PSU funds follow government policy, infra funds follow capex budgets and interest rates, healthcare follows US approvals and the rupee, small and mid caps follow money flows, value funds follow sentiment turns, and focused funds follow the manager's picks.
6. **"Who holds the leash? Is it all hunch?"** No single hand controls markets, and most big pulls (the Budget, RBI rates, SEBI orders) are public. Anyone claiming to know the winner is selling a hunch. That led to the core statement below.
7. **The honest audit.** Asked whether the study actually works this way, the answer was: partly. It rules out bad choices and replaces mood with rules, but it does not yet limit damage from shared natures, and the reports read like forecasts. Eight clarity gaps were listed (see section 4).
8. **"You are not learning from the daily exercise."** This was true. Each run recomputed and compared but carried no memory of lessons. That gap was owned, not explained away, and two things were built the same morning: a 40-day learning log and a living learnings document.
9. **One prompt for every tool.** Vipul asked for a single brief that any partner tool can follow. He refined it himself (a quiet-day rule, MISSING instead of guessing, an [Inference] label, active and archived lessons), and five fixes were suggested so the tools don't quietly disagree.

### 3. The core statement: what the math is for

Math cannot predict the future. It does three jobs:
1. **Rule out bad choices:** deep falls, slow recovery, unstable managers, governance trouble.
2. **Replace mood with rules:** decide in advance what makes you add, hold or exit.
3. **Limit damage from being wrong:** spread across funds of different nature.

Every rule, table and chart in this study is now judged by whether it serves these three jobs. We cannot carve the market's path. We can carve our own: what we hold, how much, for how long, and when we review it.

### 4. Gaps named on 26 Dec (still open)

1. Verdicts don't yet say what they mean for the money (add, hold, trim, exit).
2. The scoring windows (full history, 5 years) are not tied to the 3-year horizon.
3. The Stage 2 Top 5 goal has no tested criteria yet.
4. Nothing guards against funds sharing one nature. Six of 15 are PSU, infra or manufacturing funds, and the two PSU funds' daily moves correlate at 0.97.
5. Funds that missed the March 2020 crash look calmer in ranked tables than they may be.
6. Costs (expense ratio, exit load) are not scored.
7. Which rulebook is live: v1.3 is labelled adopted, the runs score on v1.2.2, and v1.3.1 sits outside the store.
8. Report sentences get copied forward and go stale while the numbers stay right.

### 5. What 40 days of data taught (from the learning log)

- **Verdicts were steady, and the shocks came from rule changes.** Pass counts moved only after the 3 Dec switch to the live Nifty line. None has changed since 5 Dec.
- **The buffers worked.** BOI Mfg & Infra and SBI Focused have stayed just above the line for 16 runs without flipping.
- **Each fund's nature showed.** From 16 Nov to 24 Dec, SBI Healthcare rose 12.0% while the Nifty proxy was flat, and it rose on 7 of the 13 days the Nifty fell. Quant Infra fell 8.8% and rose on none of those 13 days.
- **Several funds are one bet.** The infra funds and the small/mid funds each correlate at about 0.90 among themselves. SBI Healthcare averages about 0.62 with the rest.
- **Crash-free histories flatter.** DSP Value's worst fall is 16.5% and Bandhan Small Cap's is 18.1% from launch, while crash-tested funds fell 30.5% to 47.1%.
- **On gain vs pain over the same 5 years,** SBI Healthcare leads the Calmar ratio at 1.32, and Invesco India Mid Cap is next at 1.05.
- **40 days cannot test the goal.** There was no crash in the window; the worst Nifty day was −1.75% on 23 Nov.

### 6. Maturity in the thought process

- **From scoring to understanding.** The study began by asking "which fund passes?" It now asks "what does this teach about choosing, and what would I have had to sit through?"
- **From prediction to preparation.** Ranks and growth tables can read like forecasts. The shift is to treat the past path as an experience to survive, not a promise to collect.
- **From single funds to natures.** A fund is no longer judged alone. What drives it, and what it moves with, decides whether it adds strength or only repeats a bet already held.
- **From instinct to sharper instinct.** The reader's own simple math, subtracting growth and fall, was kept and refined into Calmar, not dismissed. The study grows the reader instead of replacing his judgement.
- **From churn to memory.** Daily runs used to start fresh. Lessons now live in a ledger with dates, evidence and a status that says whether each still holds, and are never deleted, only marked broken.
- **From many tools to one brief.** Work is spread across several tools, so a single shared brief now states the purpose, the presentation rules and the honesty rules (MISSING, never a guess; [Inference] labels; nothing carried forward unchecked).
- **From politeness to directness.** Gaps are named plainly and owned. "Partly" is an acceptable answer when it is the true one.

### 7. The structure the system now has

- **Rulebook:** the rules, each versioned with its date and reason. Changes go through a sandbox before going live.
- **Daily run:** fresh public data, scored on the live rules, with NAV dates labelled and late funds marked.
- **Living learnings document:** lessons ledger, open questions and change log, updated each day.
- **Daily report:** opens with what changed, why, and what it means. Proposed next: a "What the data is teaching us" section and a learning corner with one idea and one question.
- **Shared brief:** the same prompt for every partner tool, so they work from one understanding.
- **This narrative:** the record of how and why the system took its shape.

### 8. Waiting on Vipul

- Whether to switch the daily runs to v1.3.
- Whether to sandbox-test Stage 2 rules 1–5, and whether to run a three-way sandbox (v1.2.2, v1.3, v1.3.1).
- Yes to the 9-point report format list, and which verdict labels the shared brief should use.
- Whether the morning run should update the living learnings document daily, and whether to trim it to 10–15 active lessons.
