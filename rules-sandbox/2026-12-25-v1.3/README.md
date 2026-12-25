<style>
.markdown-body table{display:block;overflow-x:auto;-webkit-overflow-scrolling:touch}
.markdown-body table th:first-child,.markdown-body table td:first-child{position:sticky;left:0;z-index:1;background-color:#fff;border-right:2px solid #c6cbd1}
.markdown-body table tr:nth-child(2n) td:first-child{background-color:#f6f8fa}
.markdown-body table:nth-of-type(2) th:first-child,.markdown-body table:nth-of-type(2) td:first-child{width:3em;min-width:3em;max-width:3em;border-right-width:1px;border-right-color:#dfe2e5}
.markdown-body table:nth-of-type(2) th:nth-child(2),.markdown-body table:nth-of-type(2) td:nth-child(2){position:sticky;left:3em;z-index:1;background-color:#fff;border-right:2px solid #c6cbd1}
.markdown-body table:nth-of-type(2) tr:nth-child(2n) td:nth-child(2){background-color:#f6f8fa}
</style>

# Rulebook v1.3 sandbox study — baseline v1.2.2 vs v1.3 (25 Dec 2026)

Research only, not investment advice. Sandbox only: no live file (rulebook.md, daily/*, panels/*, watchlist.md, data/ledger.csv, changes.md) and no routine was changed. Both v1.3 changes are **provisional** (tested on history only).

**Data:** the 25 Dec 2026 11 AM final run (`data/2026-12-25-metrics.json`; NAV 24 Dec for 14 funds, DSP Value NAV 23 Dec, late). Manager lists from `daily/2026-12-25.md` ("Fund managers and factsheet sources") and `research/managers-aum-2026-11-26.md`. The Quant co-manager dates were re-checked in the quant factsheet, December 2026 edition (30 Nov figures), and the DSP co-manager date in AMFI SSD_12170 (source copies kept in the private research store, not in this repo).

**Method check:** the copied `pillars_cut1225.py`, rerun on the 25 Dec NAV files, reproduces the stored `pillars.json` exactly (0 differences across 15 funds). The baseline ranks were rebuilt from the rulebook mechanics (pillar score, then pass count, then 5-year growth-to-fall ratio) and match the stored ranks exactly.

## The v1.3 amendment (as published, adopted by Vipul 24 Dec 2026, 10:49 AM IST)
1. **Question A = option (b):** matched-mandate history runs from the start date of the **longest-serving manager still named on the fund**, lead or co-manager. This sets the "under 5 years: max Medium" cap and the unproven-stress window.
2. **Proposal D = option (c):** a theme spanning several sectors (PSU, infrastructure, manufacturing) counts as "single cyclical sector concentration" only when it is also stretched on valuation. The valuation test (Proposal C) is still open, so for now no fund is stepped down for a multi-sector theme alone. A true single-sector fund (SBI Healthcare Opps) keeps its flag. Governance and valuation flags are unaffected.
3. The clean rerun that waited on Question A can now run.

Baseline v1.2.2 reading: matched-mandate = the **lead** manager's start date only.

## A. Clash check

| Existing rule | What v1.3 does to it | Status |
|---|---|---|
| Data hygiene: "matched-mandate" = current mandate **and** current manager | Question A defines "current manager" as the longest-serving named manager. The mandate part (post-2018 recategorisation, mergers) is unchanged: the window still cannot start before the current mandate began. None of the three funds whose start moves has a recorded mandate change after its new start. | **Interacts** (definition filled in) |
| Tier cap "under 5 years of matched-mandate history: max Medium" | Uses the new start. Quant Large & Mid 1.89y → 7.23y and Quant Infra 1.89y → 6.62y, so the cap lifts for both; DSP Value stays under 5 years (0.61y → 2.23y). | **Interacts** |
| Unproven-stress rule (no 10%+ category fall in the window → Tail Protection Unverified, confidence max Low) | Uses the new window. DSP Value's window now includes the value-category fall of Dec 2025 to Mar 2026 (−13.1%), so it becomes stress-tested. | **Interacts** |
| Pillar A "Unverified if unstressed" | Follows the stress test. DSP Value: Unverified → Strong (its full-history worst fall −16.5% vs peer median −17.9%, worst 12 months −5.4% vs −9.3%, days under water 319 vs peer 337). | **Interacts** (and this changes rank, see B) |
| Pillar D "manager tenure" | v1.3 does not mention pillar D. Kept on the lead-manager reading, so D is unchanged for all 15. **Open point for Vipul:** if D were also read on the longest-serving manager, DSP Value and the Quant funds could gain D points. Not applied here. | **Untouched** (flagged) |
| Driver-map step-down (one tier) | Multi-sector theme flags lifted while Proposal C is open. SBI Healthcare's single-sector flag and the Quant governance flag stay. | **Interacts** |
| Ranking (pillar score, pass count, 5y growth-to-fall ratio) | Tiers never change rank. But pillar A feeds the score, so DSP Value's score rises 2 → 4 and ranks move. | **Interacts** (through pillar A only) |
| Drop rule (3-week review, below 3 of 4 dropped) | Uses pass count only. Marks unchanged. | **Untouched** |
| Handoff rule (4 weeks at 3/4 or better) | Uses pass count and clock only. | **Untouched** |
| Two-view table (fund history vs current manager = lead start) | The display split stays. Under v1.3 the "current manager" column no longer equals the matched-mandate start for 3 funds, so the column label would need a note if v1.3 goes live. | **Interacts** (label only) |
| Marks 1–4, ±0.01 buffers, live Nifty line (1.280), survival gate | Marks use each fund's full Direct history. `m2_cut1225.py` never reads `matched.json`; only `pillars_cut1225.py` (stress test, matched years) and the tier cap in `assess_1225.py` do. Verified: pass counts and marks are identical in both columns. | **Untouched** (verified) |
| Shadow columns (Martin, Omega) | Not scored. | **Untouched** |

No direct conflict found: v1.3 changes inputs to existing rules (the matched-mandate start and one driver flag), not the rules' logic.

## B. Baseline vs v1.3 — all 15 funds (25 Dec 11 AM final)

*Wide table: scroll sideways on phone. The full table is also in `comparison_v13.csv`.*

Dates are the matched-mandate start. "Fall" = the 10%+ category fall inside that window (category = the fund's SEBI category median).

| # | Fund | Baseline start (whose) · years | v1.3 start (whose) · years | Fall in window: baseline → v1.3 | Tail Protection: base → v1.3 | Driver flags: base → v1.3 | Tier: base → v1.3 | Verdict | Pass | Rank: base → v1.3 | Why it changed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ABSL PSU Equity | 22 Sep 2022 (Dhaval Gala, lead) · 4.25 | same · 4.25 | Sep 2024–Feb 2025 (−20.3%) → same | Mixed → Mixed | PSU theme flag → none | **Low → Medium** | Keep | 4/4 | 1 → 1 | Multi-sector theme no longer steps it down; still capped Medium (under 5 years) |
| 2 | Invesco India Infra | 1 Mar 2025 (Sagar Gandhi, lead) · 1.82 | same · 1.82 | Oct 2025–Mar 2026 (−12.6%) → same | Strong → Strong | capex theme flag → none | **Low → Medium** | Keep | 4/4 | 2 → 2 | Multi-sector theme no longer steps it down; still capped Medium |
| 3 | Invesco India Mid Cap | 9 Nov 2023 (Aditya Khemani, lead) · 3.12 | same · 3.12 | Sep 2024–Feb 2025 (−20.1%) → same | Strong → Strong | none → none | Medium → Medium | Watch (new) | 3/4 | 3 → 3 | No change |
| 4 | BOI Mfg & Infra | 27 Sep 2022 (Nitin Gosar, lead) · 4.24 | same · 4.24 | Sep 2024–Feb 2025 (−20.3%) → same | Mixed → Mixed | none → none | Medium → Medium | Keep | 3/4 | 4 → 4 | No change |
| 5 | Canara Robeco Infra | 26 Jun 2021 (Vishal Mishra, lead) · 5.49 | same · 5.49 | Sep 2024–Feb 2025 (−20.3%) → same | Mixed → Mixed | infra/capex theme flag → none | **Medium → High** | Keep | 3/4 | 5 → 5 | Theme step-down lifted; pillars give High; over 5 years |
| 6 | BOI Small Cap | 1 Oct 2024 (Alok Singh, lead) · 2.23 | same · 2.23 | Nov 2024–Feb 2025 (−19.8%) → same | Strong → Strong | none → none | Medium → Medium | Star (emerging) | 3/4 | 6 → 6 | No change (co-manager Nav Bhardwaj started later, Jul 2025) |
| 7 | SBI Healthcare Opps | 2 Jan 2013 (Tanmaya Desai, lead, since Jun 2011) · 13.97 | same · 13.97 | Dec 2017–Mar 2020 (−31.4%) → same | Strong → Strong | single-sector pharma flag → same | Low → Low | Star (emerging) | 3/4 | 7 → 7 | No change: true single-sector flag stays |
| 8 | Bandhan Small Cap | 28 Jan 2023 (Manish Gunwani, lead) · 3.90 | same · 3.90 | Sep 2024–Feb 2025 (−22.2%) → same | Mixed → Mixed | none → none | Medium → Medium | Keep | 4/4 | 8 → 8 | No change (co-managers started later) |
| 9 | SBI Focused | 2 Jan 2013 (R. Srinivasan, lead, since May 2009) · 13.97 | same · 13.97 | Jan 2020–Mar 2020 (−27.8%) → same | Strong → Strong | none → none | Medium → Medium | Watch | 3/4 | 9 → 9 | No change |
| 10 | ICICI Pru Mid Cap | 8 Aug 2022 (Lalit Kumar, lead) · 4.38 | same · 4.38 | Sep 2024–Feb 2025 (−20.1%) → same | Weak → Weak | none → none | Medium → Medium | Dropped 8 Dec | 2/4 | 10 → 10 | No change (overseas co-manager same date) |
| 11 | ICICI Pru Focused | 8 Aug 2022 (Vaibhav Dusad, lead) · 4.38 | same · 4.38 | Sep 2024–Feb 2025 (−15.8%) → same | Weak → Weak | none → none | Medium → Medium | Watch (new) | 4/4 | 11 → 11 | No change (overseas co-manager same date) |
| 12 | Quant Large & Mid | 3 Feb 2025 (Sandeep Tandon, lead) · 1.89 | **3 Oct 2019 (Sanjeev Sharma, co-manager) · 7.23** | Nov 2025–Mar 2026 (−13.1%) → Jan 2020–Mar 2020 (−27.9%) | Weak → Weak | governance → governance | Low → Low | Watch, governance hold | 3/4 | **12 → 13** | Longer window and no under-5-year cap, but pillars give Low and the governance flag stays; rank slips one because DSP Value moves up |
| 13 | Quant Infra | 3 Feb 2025 (Sandeep Tandon, lead) · 1.89 | **10 May 2020 (Ankit Pande, co-manager) · 6.62** | Oct 2025–Mar 2026 (−12.6%) → Sep 2024–Feb 2025 (−20.3%) | Weak → Weak | governance + infra theme → governance only | Low → Low | Governance hold | 3/4 | **13 → 14** | Same as above; theme part lifted but governance flag keeps it at Low; rank slips one |
| 14 | SBI PSU | 1 Jun 2024 (Rohit Shimpi, lead) · 2.56 | same · 2.56 | Sep 2024–Feb 2025 (−20.3%) → same | Weak → Weak | PSU theme flag → none | Low → Low | Dropped 8 Dec | 2/4 | **14 → 15** | Theme flag lifted, but pillars already give Low; rank slips one |
| 15 | DSP Value | 16 May 2026 (Abhishek Singh, lead) · 0.61 | **1 Oct 2024 (Kaivalya Nadkarni, co-manager) · 2.23** | none (deepest −6.6%) → Dec 2025–Mar 2026 (−13.1%) | **Unverified → Strong** | none → none | **Low → Medium** | Watch | 4/4 | **15 → 12** | Co-manager's window includes a 10%+ category fall, so the unproven-stress Low cap lifts; still under 5 years, so capped Medium; pillar A now scored, score 2 → 4 |

**Summary:** 4 funds change tier (ABSL PSU Equity, Invesco India Infra, Canara Robeco Infra, DSP Value), all upward. 4 funds change rank (DSP Value up 3 places; Quant Large & Mid, Quant Infra and SBI PSU each down 1). 3 funds change matched-mandate start (the two Quant funds, DSP Value). 5 funds lose a multi-sector theme flag. 8 funds are unchanged in every column: Invesco India Mid Cap, BOI Mfg & Infra, BOI Small Cap, SBI Healthcare Opps, Bandhan Small Cap, SBI Focused, ICICI Pru Mid Cap, ICICI Pru Focused. No verdict and no pass count changes.

Tier counts: baseline Low 7 · Medium 8 · High 0 → v1.3 Low 4 · Medium 10 · High 1 (corrected 25 Dec; an earlier version of this line said Low 3 · Medium 11).

Note on the fall labels: where the category fall began before the window started (BOI Small Cap, and the baseline windows of the Quant funds, plus DSP Value under v1.3), the table names the deepest fall that lies wholly inside the window. The stored stress test measures the deepest fall from any month-end inside the window, which is the same test.

## C. Replay check — would any past decision have differed?

| Decision | Funds | Pass count on the day (ledger) | Result under v1.3 |
|---|---|---|---|
| 8 Dec drops (3-week rule) | ICICI Pru Mid Cap, SBI PSU | 2/4, 2/4 | **No change.** Drops follow pass count; marks use full history. |
| 9 Dec 3-week review | ABSL PSU Equity, Invesco India Infra, SBI Healthcare Opps | 4/4, 4/4, 3/4 | **No change** (all stayed) |
| 10 Dec 3-week review | ICICI Pru Focused | 4/4 | **No change** |
| 24 Dec 3-week review | Invesco India Mid Cap | 3/4 | **No change** |
| 15 Dec 4-week handoff | BOI Small Cap, BOI Mfg & Infra, Canara Robeco Infra, Bandhan Small Cap, SBI Focused, DSP Value handed; Quant Large & Mid, Quant Infra held back on governance | 3/4 to 4/4 | **No change.** Handoff follows 4 weeks at 3/4 or better. DSP Value was handed on at Low; under v1.3 it would have been Medium, same handoff. The Quant hold is Vipul's open governance decision, which v1.3 does not touch. |
| 16 Dec 4-week handoff | ABSL PSU Equity, Invesco India Infra, SBI Healthcare Opps | 4/4, 4/4, 3/4 | **No change** |
| 17 Dec 4-week handoff | ICICI Pru Focused | 4/4 | **No change** |

The matched-mandate starts in the dated metrics files are the same on every run from 20 Nov to 25 Dec (DSP Value 16 May 2026; both Quant funds 3 Feb 2025), so the same v1.3 shifts would have applied on each past date: tier labels and DSP Value's rank would have read differently, but no drop, review or handoff outcome would have changed.

## D. What it means, in plain words

- **Four funds gain confidence, none loses it.** ABSL PSU Equity and Invesco India Infra move from Low to Medium. Canara Robeco Infra moves from Medium to High. DSP Value moves from Low to Medium.
- **Why the first three move:** they were marked down one level because they bet on one broad theme (PSU companies, or infrastructure and building). v1.3 says a broad theme is only a warning if prices are also stretched. The test for "stretched" is not agreed yet, so for now the warning is off.
- **Why DSP Value moves:** under the old rule we counted only from the new lead manager (May 2026). In that short time the value-fund group never fell 10%, so we could not tell how the fund handles a fall. v1.3 also counts the co-manager, who has been on the fund since Oct 2024. In that longer time the group did fall more than 10% (Dec 2025 to Mar 2026), so the fund has now been seen in a real fall. Its rank rises from #15 to #12.
- **The two Quant funds get longer history (about 7.2 and 6.6 years), but stay Low.** Their fund house still has an open SEBI matter, and that warning keeps them at Low.
- **SBI Healthcare stays Low.** It invests in one sector only (pharma and healthcare), so its warning stays.
- **Nothing is dropped or kept differently.** Pass counts, verdicts and the past drop and handoff decisions all stay the same.
- **Feeding a later Stage 2 Top-5 funnel (no Stage 2 rule is adopted here):**
  - *Governance gate:* unchanged. The Quant funds stay on hold until Vipul decides.
  - *Thin-margin probation:* unchanged. Buffers and marks are untouched.
  - *Proven-manager gate:* v1.3 changes what "proven" can mean. DSP Value now counts as having seen a real fall, because its co-manager was there. If a Stage 2 gate asks about the lead manager alone, DSP Value would still fail it. Vipul would need to say which reading the gate uses.
  - *One fund per theme:* v1.3 no longer marks broad themes down, so theme overlap is no longer visible in the tier. A Stage 2 "one fund per theme" rule would have to check themes directly. Proposal D also leaves open whether PSU and infrastructure count as one bucket or two.

## E. Where v1.3 does better, and where the old rules still do better

**Where v1.3 does better**
- It credits continuity. A co-manager who stayed through a manager change carries experience the lead-only reading ignored (DSP Value, both Quant funds).
- It stops treating a broad theme like a single-sector bet, which had pushed three funds down a tier for a reason that was still under debate.
- It lets DSP Value be judged on how it handled a real fall, instead of leaving it "Unverified".

**Where the old rules still do better**
- The lead manager usually makes the final calls. A long-serving co-manager may have had little say, so a longer window can overstate who steered the fund through a fall.
- Lifting the theme warning before the valuation test exists means a broad theme that *is* stretched gets no warning for now. Canara Robeco Infra reaching High rests on that gap.
- Two readings of "manager" now exist side by side (lead in the two-view table and pillar D; longest-serving for the caps), which is harder to explain and to audit.
- Quant Large & Mid's start moves back to Oct 2019, close to the co-manager reading that was corrected on 19 Nov. That is fine under v1.3, but it should be written down so the history is clear.

## F. Safe to include vs must not change

| v1.3 can safely add (sandbox-tested) | Stays frozen | Still waits on Vipul |
|---|---|---|
| Longest-serving named manager as the matched-mandate start, for the under-5-year cap and the stress window | Marks 1–4 and pass counts | Proposal C: the valuation test |
| Multi-sector theme flags lifted while Proposal C is open | ±0.01 buffers on marks 1 and 2; "on the line" label | Quant governance hold |
| Clean rerun, now unblocked | Live Nifty line (1.280) | Stage 2 shortlist rules (governance gate, thin-margin probation, proven-manager gate, one fund per theme) |
| | Survival gate | Whether pillar D tenure follows the longest-serving manager |
| | Drop and handoff clocks | |
| | Two-view split (fund history vs lead-manager period) | |
| | Pillar D as currently scored | |

## Charts
**Tier shift:** baseline tier vs v1.3 tier per fund, with matched-mandate years and rank moves.

![Tier shift, v1.2.2 vs v1.3](tier-shift-v13.png)

**Manager timeline:** lead vs longest-serving manager start per fund, against the category falls of 10%+.

![Matched-mandate timeline under v1.3](mandate-timeline-v13.png)

**Driver flags:** flags before and after v1.3.

![Driver flags before and after v1.3](driver-flags-v13.png)

## Data gaps and notes
- No co-manager start date that decides a result is unverified. Quant dates were re-read in the December 2026 factsheet; DSP's in AMFI SSD_12170.
- SBI Healthcare (Jun 2011) and SBI Focused (May 2009) managers started before Direct plans began (2 Jan 2013), so their window starts on 2 Jan 2013 either way.
- Bandhan co-managers Ritika Behera and Gaurav Satra are named on Bandhan's scheme page but not in the AMFI summary; both started Dec 2024, after the lead, so they cannot change the result.
- DSP Value's NAV is 23 Dec (late). Its November factsheet was not read; the AMFI summary was used.
- Years are shown to 2 decimals from the run data; the daily report rounds to 1 decimal (e.g. ABSL PSU Equity 4.25y shown as 4.3y).

## Files
- `compare_v13.py`: builds `comparison_v13.csv` (a JSON copy is kept in the private research store) (baseline vs v1.3 for all 15 funds).
- `catidx.py`: rebuilds the category median indexes (output kept in the private research store).
- `charts_v13.py`: draws the three charts.


Published in this repo: README.md, the 3 charts, comparison_v13.csv and the 3 scripts. Raw NAV inputs, factsheet copies and JSON outputs stay in the private research store. The scripts expect those inputs to rerun.
