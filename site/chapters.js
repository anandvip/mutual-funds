// The order of the study. This is the one file to edit when a page is added, moved or renamed.
// The page text itself is never copied here: the front page reads each page from its own address.
//
// PG: title, what it gives the reader, minutes, status, good to know, recall question, answer
const PG={
narrative:['How the study was built','The 39-day story, from one short video to a tested rulebook.',24,'Record to 25 Dec'],
spark:['The spark: power laws and fat tails','The talk that started it: a few giants make most of the wealth.',3,'Transcript','The talk’s source looked at about 26,000 American stocks from 1926 to 2016.','Which two rules does the talk give any investor?','Don’t sell a rare big winner too early, and never take a loss that could knock you out of the game.'],
granary:['Mutual fund as village granary','A fund told as a village store, with its rules and its key-holder.',5,'First draft, 21 Dec','In a real fund the key-holder is called the custodian, the elders are the trustees, and the evening price is the NAV.','Why must the key-holder be a different person from the buyer?','So that whoever chooses the grain can never walk away with it.'],
cost:['Cost of investment 2026','What a fund may charge, and what that does over 20 years.',4,'2026 edition','You never get a bill for a fund’s yearly cost. It is taken inside the daily NAV.','On ₹10 lakh growing 12% a year for 15 years, what does a 1% cost take compared with 0.5%?','About ₹3.34 lakh, in the page’s own made-up example.'],
'who-gets-the-money':['When you lose, who gets the money?','A loss has no single winner. This follows where it goes.',2,'Learning note, 25 Dec','The guidance tool in chapter 6 lets you move these prices yourself.'],
manager:['The fund manager’s role','What a manager decides, and one fund seen through four managers.',18,'Corrected 26 Nov','BOI Small Cap has had four managers since launch, which is why the study keeps asking whose record it is.','How much must a small-cap fund keep in small companies?','At least 65%.'],
glossary:['Plain-English glossary','Every term with an everyday rupee example.',6,'20 Dec','After a 30% fall, a fund must gain about 43% to get back to where it was.'],
'first-principles':['First principles','Nine principles, a ten-year check and a way to trace a bad choice.',4,'Draft, not adopted, 25 Dec','After a 30% fall, a fund must gain about 43% to get back to where it was. That is why principle 1 comes first.','From 2016 to 2020, how many of the 11 funds beat the Nifty 50 fund?','Three: SBI Focused, Invesco India Mid Cap and Quant Large & Mid.'],
rulebook:['The rulebook, v1.3','The rules themselves, with every amendment and its date.',7,'Adopted 24 Dec','A fund passes on 3 of 4 marks. That makes it worth studying. It never means buy.','How much worse than the Nifty 50 can a fall be before the survival flag goes up?','More than 15 points, on worst fall or worst 12 months.'],
'thinking-v122':['Thinking behind v1.2.2','Eight steps, each ending with the question that leads to the next.',7,'Written 25 Dec','The ±0.01 buffer works like a thermostat. Small wobbles don’t click it on and off.','On 3 December two funds lost a mark, though neither had changed. Why?','The line moved. It began to follow the Nifty’s own ratio, 1.280, in place of the fixed 1.25.'],
'thinking-v13':['Thinking behind v1.3','Two open questions, and how they were settled.',6,'Written 25 Dec','Both v1.3 changes can only raise a confidence label or leave it alone.','After a manager change, from when does a fund’s record count now?','From the start date of the longest-serving manager still named on the fund.'],
sandbox:['The v1.3 sandbox test','Old rule and new rule side by side, for all 15 funds.',16,'Test, 25 Dec','A sandbox tries a new rule beside the old one before it counts for anything.','How many verdicts changed under v1.3?','None. Four funds moved up one confidence level.'],
watchlist:['The watchlist','The funds under observation, with running notes.',9,'Dated on the page','This page gives its own dates in the text. The newest verdicts are under Today.','When is a fund dropped?','At its 3-week review, if it shows fewer than 3 of the 4 marks.'],
'driver-map':['Driver map: Invesco India Mid Cap','What tends to move one fund, checked against its past.',5,'Dated on the page','A driver map shows tendencies, not predictions.','Which sector was the fund’s largest in October?','Healthcare, at 24.61%.'],
'cover-document':['The 30-day cover document','The full account of the first 30 days, with ten conclusions.',32,'Published 17 Dec','The long sections are folded. Open only the ones you want.','Of the 15 funds watched, how many earned high confidence in 30 days?','None.'],
layers:['Fund rules in layers','Eight layers with one job each, from 15 funds to a proposed five.',6,'Draft, not adopted, 25 Dec','This is a research shortlist, not a buying list. The 3-year manager rule decides two of the five.','Can good timing rescue a fund that failed an earlier layer?','No. Conviction and timing come last, so neither can.'],
'fund-houses':['14 fund houses compared','Returns, costs and size across India’s major houses.',9,'December 2026','CAGR is the steady yearly rate that would turn the first amount into the last.','Is the five-year leader also the ten-year leader?','No. HDFC Flexi Cap leads over five years and PPFAS Flexi Cap over ten.'],
'guidance-tool':['Guidance tool','Move the prices, set a growth range and check the balance.',0,'Working tool, made-up amounts','Whatever you type stays in your own browser.','How often does the tool suggest rebalancing?','Once a year, and only for a fund outside 15% to 25%.'],
coffee:['Coffee page','A 20-minute read of the day, with your open decisions.',6,'Dated on the page','This page carries its own date at the top. The newest verdicts are under Today.'],
trail:['Trail of work','What was asked, done, checked and left open.',1,'25 Dec'],
edelweiss:['Edelweiss NCD study','Credit and after-tax study of the December issue.',7,'20 Dec'],
'epistemic-closure':['Epistemic closure','A personal reference note on what follows from what you know.',2,'20 Dec']};
// Where each page lives. own:1 keeps that page's own look and its own working parts.
const WHERE={
narrative:{at:'/narrative/2026-12-25-how-the-study-was-built/',own:1},
spark:{at:'/capgrowfat.html'},
granary:{at:'/granary/mutual-fund-as-granary.html'},
cost:{at:'/granary/mf-cost-of-investment-2026.html',own:1},
"who-gets-the-money":{at:'/learnings/where-losses-go/'},
manager:{at:'/research/fund-manager-baseline/'},
glossary:{at:'/study/glossary/'},
"first-principles":{at:'/learnings/first-principles/'},
rulebook:{at:'/method/rulebook/'},
"thinking-v122":{at:'/method/narrative/v1.2.2/'},
"thinking-v13":{at:'/method/narrative/v1.3/'},
sandbox:{at:'/rules-sandbox/2026-12-25-v1.3/'},
watchlist:{at:'/method/watchlist/'},
"driver-map":{at:'/method/drivers/invesco-india-mid-cap/'},
"cover-document":{at:'/research/cover/'},
layers:{at:'/learnings/rules-layers/'},
"fund-houses":{at:'/study/amc-comparison-late-2026/',own:1},
"guidance-tool":{at:'/learnings/guidance-tool/',own:1},
coffee:{at:'/decide/',own:1},
trail:{at:'/learnings/trail/'},
edelweiss:{at:'/study/edelweiss-ncd-dec-2026/',own:1},
"epistemic-closure":{at:'/decide/epistemic-closure/'}};
// Old index pages and where they now lead
const LEADS={'/':'home','/README.md':'home','/study/':'chapter-2','/method/':'chapter-3','/method/narrative/':'chapter-3','/learnings/':'record','/cards/':'today','/reports/':'record','/reports/latest/':'today'};
// Chapters: name, question, opening words, pages in reading order
const CH=[
['Why this study began','What are we looking for, and why?','A short video said that a few rare winning years make most of the wealth. One question grew from it: which funds can catch those years without a fall that knocks you out?',['narrative','spark']],
['How a mutual fund works','Who holds the key, and who is paid?','Start with a village store of grain. Once its rules make sense, so do the trust, the custodian and the daily price. Then see what all of it costs.',['granary','cost','who-gets-the-money','manager','glossary']],
['The rules','How do we choose without fooling ourselves?','The rules were written down before the results came in. Each one has a reason, and a new one is tested beside the old before it counts.',['first-principles','rulebook','thinking-v122','thinking-v13','sandbox']],
['The daily watch','What happened, and did it matter?','Fifteen funds were watched, day after day, on a fixed clock. Most days the right answer was to do nothing.',['watchlist','driver-map']],
['What we found','Which funds came through, and why?','Thirty days of watching led to ten conclusions. The layers then narrow 15 funds to a proposed five, for study and not for buying.',['cover-document','layers','fund-houses']],
['Holding and deciding','What do I do when it falls?','A fall tests the holder more than the fund. These pages help you tell bad weather from a broken engine before the day comes.',['guidance-tool','coffee']]];
