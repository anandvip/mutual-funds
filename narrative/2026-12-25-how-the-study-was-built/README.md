# How the fat-tail mutual-fund study was built

*A 39-day narrative record (17 Nov – 25 Dec 2026) for `mf.vipulanand.in`. Lead researcher: Vipul Anand, farmer researcher, with the research and docs team. Research only, not investment advice · tendencies, not predictions.*

> **The North Star (never changes):** Find direct-plan growth equity funds that can multiply capital through rare big winning years, without ever taking a loss that knocks us out. Every rule change must serve this sentence.

---

## Layer 1 · The 30-Second Overview

Over 39 days, one question—how to find equity funds capable of rare big winning years without taking a knock-out loss—grew from a short video into a tested rulebook, 15 tracked funds, and a simpler way to read daily numbers.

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
3. Switching live daily runs from v1.2.2 to v1.3.
4. Stage 2 shortlist rules (Top 5 by March close, including Low-confidence eligibility, PSU+Infra theme grouping, and the DSP Value co-manager precedent).
5. The v1.3.1 candidate (waits for a second sandbox run).
6. Manager definition alignment (Lead Tenure vs Team Continuity), Proposal B, and written rationale for A(b) and D(c).
7. Adding quarterly SEBI Skin-in-the-Game disclosures to Driver Maps, and continuing weekly Monday presentation iterations.

**Credits:** Lead researcher Vipul Anand (farmer researcher), with the research and docs team.  
*Research only, not investment advice · tendencies, not predictions.*
