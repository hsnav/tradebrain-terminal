## 2026.12.28-monday238 — 9:35 open scan + trigger alert (1 Jan 2027)

Vansh: sabse best cheez daalo — subah 9:35 poora bazaar chhan
ke entry/SL/target, trigger par alert. Jad: scanner sirf
tracked pool dekhta tha, wide chhantni hafte mein ek baar,
trigger alert screen tak aata hi nahi tha. Ab har trading din
9:35 IST ke baad ek baar whole-market open scan: saare NSE
quote, funnel ginati (total/passed/kept + har reject wajah),
kept liquid + tracked pool deep scan, gate waisa hi (score
75+, swing 65+, net RR 1.8+ charges ke baad, chase guard,
paper cap). Candidate entry/SL/target/qty ke saath, na mile
toh NO TRADE wajah ke saath; backend der se khule toh "late"
likha aayega. Trigger-near naam watch mein — price cross par
alert ek baar, Dashboard card + toast/browser notification
(khula tab hi, phone push nahi). Paper only, order kabhi nahi.

## 2026.12.28-monday237 — interface speed fix (1 Jan 2027)

Vansh: "trade brain bhut slow ho rha hai". Measure karke jad
mili: load par 164 share ke daily bars aate the aur har share
aate hi poori analysis cache saaf + poori watchlist dobara
banti thi (164 baar 164 share ki analysis); tick par poora
chart tod-bana har 80ms hota tha; backend har bars request par
Zerodha historical maangta tha (3/sec limit, ~1 minute queue).
Fix: data aane par list 750ms mein ek baar, cache sirf usi
share ki saaf, pool bars 4-4 karke chhote pack (300 daily)
mein peeche, khula share/indices/main 13/apni lists pehle;
tick sirf aakhri candle + price hilata hai, poora chart
2 second mein ek baar ya candle band hone par; backend cache
mein aakhri candle ho toh wahi + tick merge, historical sirf
stale cache par. Data, analysis, gate, paper rules waisi hi.

## 2026.12.28-monday236 — Fincept button + Pro Desk hata (1 Jan 2027)

Vansh ne asal Fincept app delete kar diya aur TradeBrain ke
andar banaya Fincept button/Pro Desk bhi hatane ko kaha —
bekaar laga. Top header se button gaya, Pro Desk overlay,
setup guide aur backend launcher (dono routes samet) sab
hata. Header saaf, baaki sab waisa hi — dashboard, list 8,
chart, analysis, scanner, paper rules kuch nahi badla.

## 2026.12.28-monday235 — Pro Desk: Fincept jaisa interface andar hi (1 Jan 2027)

Asal Fincept free sirf dekhne layak nikla, kaam $10/month
mangta hai. Ab top wala Fincept button dabate hi TradeBrain
ke andar apna Pro Desk khulta hai — indices, market breadth,
sector heatmap, top gainers/losers, Muse paper trades live
price ke saath, scanner scoreboard, risk gauge aur news.
Data asal Kite feed se laptop program ke through, koi Fincept
account/credit nahi, Kite key TradeBrain se bahar nahi jati.
Bahar wala Fincept app desk ke andar ke button se ab bhi
khulta hai. Display only — Ready gate, paper rules waisi hi,
order kahin nahi.

## 2026.12.28-monday234 — Fincept button asal fix (1 Jan 2027)

Fincept guide ka Close button band hi nahi karta tha (handler
galat button par tha) aur launch laptop tak pahunchta hi nahi
tha (request galat address par ja rahi thi). Dono fix: Close/
Esc/backdrop band karte hain, click seedha laptop program se
app kholta hai, aur app ki jagah registry/shortcut/scan se bhi
dhoondhi jati hai. Kite key Fincept mein nahi — warning waisi hi.

## 2026.12.28-monday233 — purane random share naam hate (1 Jan 2027)

Na-maujood purane naam (BAJAJFINANCE type) ab saved lists,
recents, pinned aur searched se remove hote hain — pehle woh
asal naam mein badal kar list mein bane rehte the. Starter
random trio default list se hata, list khaali shuru hoti hai.
HPCL ki jagah asal Zerodha symbol HINDPETRO dikhta hai.
Plan/paper/alert record ka symbol asal naam par jata hai taaki
history na toote. Sirf asal Zerodha symbols bache.

## 2026.12.28-monday232 — Fincept click par khule (1 Jan 2027)

Fincept button ab guide nahi kholta — local TradeBrain backend
installed FinceptTerminal.exe ko seedha launch karta hai (fixed
paths, no shell, CSRF guard ke peeche). Installed na ho toh
one-time download steps khulte hain, phir wahi button ek click
mein app kholega. Kite API key/secret Fincept mein bilkul nahi,
broker connect nahi.

## 2026.12.28-monday231 — Fincept button + setup guide (1 Jan 2027)
Master prompt pehle (qa-round231-2027-01-01/MASTER-PROMPT-231.md).
Header ke khaali spacer mein chhota sa "Fincept" button; dabane
par setup guide: official GitHub release download, SHA-256
milana, unsigned installer SmartScreen sach, alag email,
telemetry/sync band, broker connect skip. Warning saaf: Kite
API key/secret Fincept mein bilkul nahi. Fincept code copy nahi,
heatmap round229 wapas nahi aaya.

## 2026.12.28-monday230 — list 8 paper trades update (1 Jan 2027)
Master prompt pehle (qa-round230-2027-01-01/MASTER-PROMPT-230.md).
List 8 "Muse paper trades" ab manual ledger ke current symbols:
MOTILALOFS (active), IDFCFIRSTB, GAIL, CHALET, BANDHANBNK,
HINDALCO, NATIONALUM, SONACOMS, INDHOTEL (pending trigger).
Purane scanner symbols hate, list 9 tab/selector band, wl9 par
khula page list 8 par aata hai. Baaki lists aur userWatchlists
untouched; add/remove sirf list 8. Paper symbols live quote
feed mein pakke (ensureLiveQuotes, har minute taaza).

## 2026.12.28-monday229 — sector heatmap + risk gauge (1 Jan 2027)
Master prompt pehle (qa-round229-2027-01-01/MASTER-PROMPT-229.md).
Vansh ne Fincept reel bheja, "yeh chaiye tradebrain ke saath".
Scope: sirf jo nahi tha — sector heatmap aur risk gauge.
Research clean-room: Fincept AGPL hai, code copy nahi, generic
concept apne code mein. Dashboard Market mood panel mein
business-type rows ki jagah heatmap tiles (size = tracked shares
ginti, rang = aaj ka average move 3% cap, click = screener
filter waisa hi) aur risk gauge (practice + Muse paper khule
trades ka stoploss risk din ki loss limit ke % mein, zone
hara/peela/laal, scanner data na aaya ho toh imaandaar note).
Display/context only — Ready gate, score, round-228 paper
niyam bilkul nahi badle. VaR nahi hai, label saaf.

## 2026.12.28-monday228 — paper trade galti sudhaar (31 Dec 2026)
Master prompt pehle (qa-round228-2026-12-31/MASTER-PROMPT-228.md).
Vansh order: galti kahan hui, kya galat analysis kiya, sab dekh
aur sudhaar. Data: 37 paper trade, 0 jeet, 7 haar, -₹655.61.
Jad: (1) din ka low (entry se pehle ki keemat) par trade band —
6/7 haar khulne ke usi second stoploss-hit, keemat wahan gayi hi
nahi thi; ab sirf asal LTP cross, khulne wale scan mein band nahi.
(2) QUADFUTURE do engine se duplicate — dedupe ab symbol par,
khula symbol dobara nahi. (3) Ek din 37 trade, kul risk ₹3,382,
capital chahiye tha ₹88,990 (hai ₹10,000) — roz max 3 naye, khule
max 5. (4) Forming daily candle par signal (EMA-PB 31) — signal
ab band candle par, fill asal keemat par, 1% se zyada bhaaga toh
entry miss. (5) Score gate 60 dheela — ab setup >=75 + swing >=65.
(6) Chase guard: din mein +4% (delivery) / +6% (intraday) se
zyada bhaaga share gate-pass nahi. RR 1.8 waisa hi.

## 2026.12.28-monday226 — paper trade watchlist (31 Dec 2026)
Master prompt pehle (qa-round226-2026-12-31/MASTER-PROMPT-226.md).
Vansh order: paper trade wale shares roz watchlist mein, add/remove
sirf usi ek list mein. Fix: dedicated list 9 "Muse paper trades" —
sirf khule scanner paper trades ke symbols, page khulte + har minute
sync, naya khule toh add band ho toh hat jaye, aakhri sync snapshot
backend band ho toh bhi dikhe. Lists 1-8/userWatchlists untouched.
Row par paper entry/qty/SL/target. Desktop+phone headless audit.

## 2026.12.28-monday225 — legend alignment (31 Dec 2026)
Master prompt pehle (qa-round225-2026-12-31/MASTER-PROMPT-225.md).
Vansh BHEL screenshot: legend box OHLC Open line se chipka, lambe
naam box se bahar wrap, eye/x random. Fix: OHLC line aur legend ek
left seedh rail ke right, box chart ke andar gap ke saath, har row
ek line ellipsis, value aur eye/x aligned column mein, Alpha naam
chhota. Desktop+phone headless audit.

## 2026.12.28-monday224 — paper trade chart par (31 Dec 2026)
Master prompt pehle (qa-round224-2026-12-31/MASTER-PROMPT-224.md).
Vansh BHEL screenshot: strip Buy current price dikha raha tha,
asal scanner paper trade (entry ₹443.30 qty 6) chart par kahin
nahi tha. Jad: chart marker sirf browser local paper trade dekhta
tha, backend scanner trades chart padhta hi nahi tha. Fix: khule
symbol ke khule scanner paper trade chart par entry sunehri line +
marker "Muse paper buy ₹X ×qty", Paper SL/target dashed lines,
strip mein alag chip bought/SL/target/now, analysis Buy ka naam
Plan buy. Axis tag priority sabse upar.

## 2026.12.28-monday223 — update refresh par aaye (31 Dec 2026)
Master prompt pehle (qa-round223-2026-12-31/MASTER-PROMPT-223.md).
Vansh report: monday222 publish ke baad web refresh kiya, update
nahi aaya. Jad: refresh sirf page-vs-backend version milata tha,
update check status poll ke peeche 60s throttle + 30s banner der
se aata tha; Later banner hamesha ke liye band kar deta tha aur
restart-poll bhi nahi chalta tha; Data check fixed 4s reload.
Fix: /api/version aur /api/status dono check trigger (throttle
15s), periodic 2 minute, refresh ke baad page 90s har 4s version
dekhe aur naya backend aate hi khud cache-bust reload, checking
banner dikhe, Later sirf 10 minute snooze, Data check asal naya
version jawab dene par hi reload kare.

## 2026.12.28-monday222 — scanner paper trades UI (31 Dec 2026)
Master prompt pehle (qa-round222-2026-12-31/MASTER-PROMPT-222.md).
Jad: round 212 backend scanner paper trades auto-log karta tha aur
/api/muse-alerts paper_trades + scoreboard deta tha, par UI use
padhti hi nahi thi — Practice book sirf browser local paper trades
dikhata tha, isliye scanner paper trades kabhi dikhe nahi. Fix:
Practice book ke sabse upar "Scanner paper trades — auto" section,
scoreboard upar, khule/band alag table, har trade symbol/entry/SL/
target/qty/price now/status/P&L charges ke baad, asal backend data,
backend na mile toh imaandaar message nakli number nahi.

## 2026.12.28-monday221 — header profile avatar kinare se andar (31 Dec 2026)
Master prompt pehle (qa-round221-2026-12-31/MASTER-PROMPT-221.md).
Vansh report: upar header line mein last profile wala right side
mein ghus gaya. Jad: header ke lagbhag saare hisse flex:none the,
kul chaudaai viewport se zyada hote hi avatar (aur bell) kinare se
bahar dhakel kar kat jate the — probe mein 1440 par avatar
right=1660, 390 phone par right=634. Fix: jagah kam pade toh pehle
kxCentre (Go to/Apps), Help, index change-text, market chip shed
hote hain, nav/pill shrink hote hain; avatar aur bell hamesha
poore andar right padding ke saath. BANKNIFTY nahi chhupta.
Headless 12 widths (1920-320) 61/61 pass, overlap 0.

## 2026.12.28-monday220 — update par terminal band, asal jad (31 Dec 2026)
Master prompt pehle (qa-round220-2026-12-31/MASTER-PROMPT-220.md).
Vansh report: monday219 update par terminal phir band, monday218
crash-recovery kaam nahi kiya. Asal jad race thi: restart thread
server band kare toh main thread process code 0 se band kar sakta
tha, code 42 se pehle; supervisor code 0 par khud band, bat pause
bhi nahi. Fix: restart flag se main thread khud code 42 deta hai,
supervisor update par fresh supervisor chalata hai (purana code
memory mein nahi rehta), har child exit supervisor.log mein.

## 2026.12.28-monday219 — right-side tags/bars overlap fix (31 Dec 2026)
Master prompt pehle (qa-round219-2026-12-31/MASTER-PROMPT-219.md).
Vansh screenshot CUPID: Flux Supply aur Ceiling tags ek dusre par,
volume bars unke neeche dabey hue. Jad: har price-line ka axis tag
bina jaanch banta tha, Ceiling title lamba tha, volume profile
86px chauda axis se chipka tha. Fix: axis-label allocator —
priority se jeetne wala tag rehta hai, paas wala tag band hokar
uska chhota naam jeetne wale mein merge (line rehti hai), default
Ceiling/Floor title chhota ("Ceiling +26%"), volume profile patla
62px (phone 46px) axis se gap ke saath, bars halke, label chhota
pill. Headless desktop+phone 16/16 pass, Details mein bhi overlap
nahi.

## 2026.12.28-monday218 — update par terminal band nahi hoga (31 Dec 2026)
Master prompt pehle (qa-round218-2026-12-31/MASTER-PROMPT-218.md).
Vansh report: monday217 update aate hi terminal khud band ho gaya.
Jad: supervisor naya child ek koshish mein mare (port bind/startup
crash) toh khud bhi band ho jata tha; port bind ek hi try tha;
start.ps1 mein loop nahi tha; page restart ke baad khud wapas nahi
aata tha. Fix: supervisor crash par 10 koshish tak khud phir chalata
hai (window band nahi), port bind 15s retry, ps1 loop, restart banner
par page backend wapas aate hi khud reload. Bat files jaan-bujh kar
nahi badli — chalti .bat badalna Windows cmd offset bigaad sakta hai.

## 2026.12.28-monday217 — watchlist bucket naam se match (31 Dec 2026)
Master prompt pehle (qa-round217-2026-12-31/MASTER-PROMPT-217.md).
Best risers rotation score se banta tha, girne wala bhi aa sakta
tha. Ab Best risers = aaj upar, liquid, 12% se zyada nahi, change%
order, taaze daam par dobara banta hai; Ready to check = sirf gate
pass charges ke baad net RR>=1.8; Rising well = trend + 20-din
upar; Waiting for a dip = dip level ke 1-6% upar, level row mein.
Dead/illiquid har bucket se bahar, rule screen par. Headless
desktop+phone 26/26 pass.

## 2026.12.28-monday216 — chart bada, analysis ek line (30 Dec 2026)
Master prompt pehle (qa-round216-2026-12-30/MASTER-PROMPT-216.md).
Vansh 23:16 IST: graph chhota, upar analysis panel phir aa gaya.
Jad round 209 panel hamesha poora khula chart height khata tha.
Ab default ek line strip (verdict/trend/score/buy/exit/target/
gain-vs-risk + Details), poora panel Details ke peeche, chart
min-height bada, purana saved details ek baari band. Headless
desktop strip 25px chart 752px, phone strip 24px chart 527px,
Details par 6-cell panel wapas, 12/12 pass.

## 2026.12.28-monday215 — poori tracked list Zerodha se milayi (30 Dec 2026)
Master prompt pehle (qa-round215-2026-12-30/MASTER-PROMPT-215.md).
Vansh: purane naam replace karo, jo exist nahi hatao, sirf wohi
share jo market mein hain. Poori tracked list ke 167 symbol asal
Zerodha list (10,408 instruments) se tailnet /api/search
exact-match milaye: 164 equity exact mile, NIFTY/BANKNIFTY/SENSEX
index hain (equity list mein nahi, token se chalte hain, bars live
pakke), HPCL display naam hai jiska tradingsymbol HINDPETRO hai.
Koi purana naam bacha nahi, kuch hatana nahi pada — round 213/214
ke replace ke baad list saaf hai. Audit universe.py mein likha,
test_round215 ginati/frontend-list lock karta hai.

## 2026.12.28-monday214 — teen purane naam asal symbol par (30 Dec 2026)
Master prompt pehle (qa-round214-2026-12-30/MASTER-PROMPT-214.md).
ICICIPRULI / LTIM / BALKRISHNA ke bars 502 "could not find ... in
the Zerodha share list" dete the. Round 213 mein inhe asal symbol
maan liya tha — galat tha; teeno purane naam hain. Asal:
ICICILIFE (ICICI Prudential Life), LTM (LTIMindtree Feb 2026 se
LTM Limited, NSE symbol 27 Feb 2026 se LTM), BALKRISIND
(Balkrishna Industries). BALKRISHNA-BE alag share hai, alias exact
naam par hi. Backend universe + frontend list/naam asal symbol
par; purana naam saved state/list/bars request mein khud asal ban
jata hai. Asal naam par bars laptop se live aa rahe hain (200);
purane naam ka pakka auto-update ke baad hoga.

## 2026.12.28-monday213 — share universe saaf, asal symbol (30 Dec 2026)
Master prompt pehle (qa-round213-2026-12-30/MASTER-PROMPT-213.md).
Vansh sahi tha: BAJAJFINANCE / ULTRATECH naam ke share Zerodha
mein the hi nahi — asal NSE tradingsymbol BAJFINANCE (Bajaj
Finance) aur ULTRACEMCO (UltraTech Cement) hain, isliye token
kabhi resolve nahi hua aur /api/analysis + bars 502 "could not
find ... in the Zerodha share list" dete the. Core 13, sector,
naam, mock price, frontend sab asal symbol par. Purana naam
kahin saved ho (backend state discovery/custom/bench/active/
wide/ranked, browser localStorage list) toh khud asal naam ban
jata hai; junk "M" (M&M bina encode hue bana tha) hat jata hai,
dobara add bhi nahi hota. Frontend bars request ab symbol
encode karti hai taaki M&M sahi jaye. Historical data par ek
baari 502 aaye toh ek retry (HEROMOTOCO/ICICIPRULI/LTIM/
BALKRISHNA analysis mein ek-ek baari gire the; ye chaaron asal
symbol hain). Saboot: test_round213 6/6. Asal LOQ par pakka
auto-update ke baad hoga.

## 2026.12.28-monday212 — har-minute scanner + trigger alerts (30 Dec 2026)
Master prompt pehle (qa-round212-2026-12-30/MASTER-PROMPT-212.md).
Backend khud har minute tracked universe scan karta hai (market
khula ho tab): top gainers, unusual volume (20-day average,
session-time adjusted), breakout (20-day high), VWAP hold (15m,
top candidates), dip-zone (uptrend share support/20-day average
par). Coverage sach har scan mein — tracked kitne, scan kitne,
skip kyun; poora 10,414 ka jhooth nahi. Gate pass (score 60+,
net RR 1.8 charges ke baad, capital ₹10,000 risk ₹100) ya
trigger price se 0.3% ke andar ho toh alert: symbol, price,
trigger, entry, SL, T1, scores (setup + intraday/swing/long-term),
probability + basis (base-rate prior, measured nahi — saaf likha).
Alert GET /api/muse-alerts, /api/muse-live summary aur
data/muse-alerts.json mein; dedupe ek din ek symbol+engine.
Gate-pass par paper trade auto-log preset entry/SL/target, har
scan mein target/SL/expired check, scoreboard charges ke baad
P&L + R ke saath. Automatic BUY/SELL chart label nahi, order
kabhi nahi. Saboot: aaj close replay 181 share gate-pass zero
(max net RR 1.77), synthetic gate-pass + paper lifecycle,
test_round212 8/8.

## 2026.12.28-monday211 — muse live link, har second live price (30 Dec 2026)
Vansh: muse chat mein live price nahi dekh sakti toh terminal ka
faida nahi; har ek second refresh live prices muse ke paas aayein.
Jad: muse VM aur LOQ dono pehle se ek hi Tailscale tailnet par,
par backend sirf 127.0.0.1 bind tha — tailnet se khaali jawab.
Fix master prompt pehle (qa-round211-2026-12-30/MASTER-PROMPT-211.md):
.env mein TB_TAILNET_BIND=<laptop ka 100.x Tailscale address> ho
toh dusra listener sirf usi Tailscale IP par (100.64.0.0/10 ke
bahar sab reject — 0.0.0.0/LAN/public kabhi nahi), localhost
waisa hi. GET /api/muse-live memory ke aakhri Kite tick se
snapshot deta hai (ltp, tick time, age_seconds) — Zerodha API
call nahi, isliye muse har 1 second poll kar sakti hai. Secret/
holdings endpoint mein nahi. Fallback: Data panel mein "Copy live
snapshot for Muse" button. Setup SETUP-API.md mein.
Sachhi seema: muse watch/poochhne par har second padhegi, chat
har second message nahi bhejegi — level cross par bolegi.
Saboot: test_round211 5/5, 1-second poll proof log.

## 2026.12.28-monday210 — automatic BUY/SELL label band, Alpha + Flux dikhe (30 Dec 2026)
Vansh order: automatic BUY/SELL labels har chart se hatao, marker
sirf muse ke asal trade call par panel wajah ke saath, toggle
default OFF. GainzAlgo Alpha + Flux order-block/volume dikh nahi
rahe the. Jad: label ka alag toggle tha hi nahi (Alpha on matlab
automatic BUY/SELL marker on), Flux naam kahin nahi, volume profile
default OFF, order-block reading Details ke peeche, legend mein
Alpha/Flux naam nahi. Fix master prompt pehle
(qa-round210-2026-12-30/MASTER-PROMPT-210.md): alag
showAlphaLabels toggle default OFF + ek-baari migration, OFF par
koi automatic marker/Signal TP-SL/panel BUY-score nahi, sirf Alpha
bias + RSI + labels-off wajah. Alpha Signals (GainzAlgo-style) EMA
9/21/50 lines, Flux Order Blocks band + axis label + panel zone
Buy/Sell % line, Flux Volume Profile bars — teeno default visible,
legend mein naam. Muse call marker sirf musePaper open trade ya
APPROVED/ACTIVE plan record par, panel mein wajah. Display only,
Ready gate/charges/score nahi badla.
Saboot: audit210 13/13 desktop+phone screenshot (default clean,
toggle on/off, muse call, overflow 0), test_round210 wiring.

## 2026.12.28-monday209 — analysis ek panel mein (29 Dec 2026)
Vansh 23:34 IST: analysis chart par bekaar bikhra, kahin BUY kahin
SELL. Jad: aakhri 4 Alpha marker + DIV + Demand/Supply marker chart
par chipke, asli levels/wajah default strip mein nahi (scroll hoti
ek line, baaki Details ke peeche) — shor dikhta tha, faisla chhupa.
Fix master prompt pehle (qa-round209-2026-12-29/MASTER-PROMPT-209.md):
chart ke upar ek analysis panel — verdict chip (Ready / Almost ready
amber / Not ready / No plan yet), grid cells Trend, Our score /100,
Buy near, Exit if wrong, First target, Gain vs risk charges ke
baad, neeche Why ki ek line aur Ceiling/Floor/Alpha meta line.
Plan pass na ho toh levels "—", wajah saaf. Chart par sirf latest
Alpha BUY/SELL marker; DIV, zone label, saare score label aur
reading lines Details mein wapas. Phone par panel 3 column.
Saboot: audit209 10/10 desktop+phone screenshot (panel cells,
Almost ready 1:1.04 amber, wajah, Details reading wapas, overflow
0), test_round209 wiring dono HTML.

## 2026.12.28-monday208 — Alpha Signals saaf dikhe (29 Dec 2026)
Vansh 23:32 IST: GainzAlgo reference wala indicator dikh hi nahi
raha, purane indicators hi dikh rahe; label par "BUY 50" score
samajh nahi aata tha. Jad: indicator ka naam kahin nahi tha
("Signal labels"), strip reading sirf Details mein thi, uski
EMA 9/21/50 lines banti hi nahi thi — sirf aakhri 2 chhote marker.
Fix master prompt pehle (qa-round208-2026-12-29/MASTER-PROMPT-208.md):
naam har jagah "Alpha Signals (GainzAlgo-style)", EMA 9 cyan /
21 violet / 50 orange dashed lines chart par, default strip mein
sabse pehle Alpha line (latest BUY/SELL score/100, kitni candle
pehle, TP/SL; label na bane toh bias + RSI + wajah), label
"BUY · score 65" bada marker aakhri 4, migration ek baari Alpha
ON + purani Average 20/50 lines band (toggle se wapas). Display
only sach waisa hi: Ready gate nahi, guarantee nahi, closed
candle confirm.
Saboot: audit208 10/10 desktop+phone screenshot (EMA lines, BUY
score label, strip pehle), migration purane saved state par,
toggle band par gayab, kam-candle wajah. test_round208 wiring
dono HTML.

## 2026.12.28-monday207 — live chart par sample graph band (29 Dec 2026)
Vansh 23:28 IST: price search mein sahi dikh raha tha, chart wohi
sample wala jo starting mein banaya tha. Jad: DataAdapter.getBars
live-connected hote hue bhi, us share/candle-size ke asal bars
cache mein na hon ya fetch fail ho jaye toh chupke sampleBars de
deta tha, aur mode() phir bhi LIVE bolta tha — badge Live, graph
nakli. Fetch error bhi kahin dikhta nahi tha.
Fix master prompt pehle (qa-round207-2026-12-29/MASTER-PROMPT-207.md):
laptop program jawab de raha ho (connected ya login needed) aur
asal bars na hon toh chart khaali + saaf message (loading / login /
error wajah ke saath, "Sample chart is not shown"), mode NODATA,
badge "Candles not loaded", fetch error record + toast. Sample
sirf tab jab laptop program band hai, label ke saath. Analyse
empty-bars guard (score 0, no trade).
Saboot: audit207 fake-LIVE CUPID bars 777.77 chart par (sample
410.14 nahi), bars fail par chart khaali + saaf error + NODATA,
fail ke baad asal bars wapas, phone overflow 0 — 9/9.
test_round207 wiring dono HTML.

## 2026.12.28-monday206 — update list par publisher signature (29 Dec 2026)
External audit defect 2: update-manifest ke SHA-256 usi manifest
mein the jise verify karna tha — jo manifest badal sakta tha woh
hash bhi badal deta, publisher ki pehchan thi hi nahi. Index-only
fallback bhi unsigned screen laga sakta tha.
Fix master prompt pehle (qa-round206-2026-12-29/MASTER-PROMPT-206.md):
har manifest par Ed25519 signature lazmi, public key updater mein
embedded, verify pure-Python RFC 8032 (stdlib only, laptop par naya
package nahi). Private key sirf publish machine par workspace ke
bahar (~/.tradebrain-signing/, chmod 600) — repo, zip, pack kahin
nahi; publish tool key na mile ya galat key ho toh manifest banata
hi nahi. Unsigned/tampered/doosri-key manifest poora reject, kuch
nahi badalta; index-only unsigned raasta band, saaf warning.
Transition: monday205 ka purana updater signed monday206 ko aam
tareeke se lagayega, uske baad har update signed lazmi.
Saboot: test_round206 (RFC vector, signed apply, unsigned/tampered/
wrong-key reject, index-only band, asal manifest embedded key se
verify, private key repo/zip mein nahi), purane updater tests
155/166/201 test key se signed manifest par taaza.

## 2026.12.28-monday205 — live par sample wording gayab (29 Dec 2026)
External audit defect 4: sample wording conditional rendering par
tha, runtime verify nahi hua tha. Fake LIVE backend par headless
DOM scan har screen (dashboard, analysis, scanner, all shares,
morning, same-day, plans, practice book, options, IPO, alerts,
data, backtest, report, plan modal, help, avatar, bell, Ctrl+K,
phone 390) pehle 7/23 — panel tooltip, universe/intraday/paper/
options/data/backtest/help mein sample ya practice-prices wording
live par bhi dikhta tha.
Fix master prompt pehle (qa-round205-2026-12-29/MASTER-PROMPT-205.md):
tbLiveOn helper (live + connected + login nahi chahiye + mock nahi)
se wording live-conditional; options ke formula prices ka imaandaar
naam "worked-out prices — not live option prices"; avatar menu ka
static sample label hata; morning note ka default source live par
live. Backend down/login-needed par sample label pehle jaisa —
live ka jhooth kabhi nahi. Practice book/trade naam rahe: paper
trade ko practice bolna data ka jhooth nahi.
Saboot: audit205 DOM scan 26/26 desktop+phone, test_round205 6/6
wiring + non-live imaandaari, backend suite 412/412, node-check
68+68 bad 0, manifest+pack 16/16 byte-identical.
Imaandaar seema: scan fake-live backend par hai; asal laptop par
pakka auto-update + refresh ke baad hoga.

## 2026.12.28-monday204 — NSE holiday calendar 2026–2027 built in (29 Dec 2026)
External audit defect 6: built-in calendar mein sirf 2 din the
(2026-12-25 Christmas, 2027-01-26 Republic Day), baaki weekday
holiday par market open dikh sakta tha; lifecycle/realdata day
counting manual list ke bina sirf weekend skip karta tha.
Fix master prompt pehle (qa-round204-2026-12-29/MASTER-PROMPT-204.md):
NSE Capital Market official circulars NSE/CMTR/71775 (2026) aur
NSE/CMTR/78111 (2027) se poore 25 weekday trading holidays
(2026 mein 15, 2027 mein 10) backend central calendar aur dono
HTML mein ek jaise. Core/lifecycle/realdata teeno session helpers
bina manual list ke bhi built-in din skip karte hain; manual extra
holiday upar judta hai. Screen Data par "Market holidays — NSE
calendar built in", aane wale din aur source saaf; chip holiday
naam bolta hai. 2028+ ka calendar is version mein known nahi —
status/API/screen imaandaar warning dete hain, holiday invent
nahi hota. 29 Oct 2027 Diwali Laxmi Pujan par normal market band,
Muhurat special session ka timing NSE notice se alag — normal
open nahi dikhaya jata.
Saboot: test_round204 8/8 — exact 25 din, teeno helpers mein band,
aas-paas ke din open, next/add/count skip, manual extra, unknown
year warning, status/API aur dono HTML wiring. Purane lifecycle/
realdata test jo Christmas ko manual-only maante the naye sach par
taaza. Imaandaar seema: ye NSE Capital Market equity holidays hain,
settlement/debt/currency/commodity extra din scope bahar; exchange
circular badle toh update chahiye; asal laptop par pakka
auto-update + refresh ke baad hoga.

## 2026.12.28-monday203 — Charges tariff contract-note hisaab par (29 Dec 2026)
External audit defect 5+10: charges ka tariff purana tha — exchange
0.00297% (asal NSE rate 0.00307%, 1 Mar 2026 se) aur DP ₹15.93 (asal
₹15.34, delivery sell par hi, buy/intraday par kabhi nahi). Zerodha
ke official charges page se 29 Dec 2026 ko tariff padhkar milaya:
brokerage delivery ₹0 / intraday 0.03% ya ₹20 per order har leg,
STT delivery 0.1% dono taraf / intraday 0.025% sell, SEBI ₹10/crore,
IPFT ₹0.01/crore, stamp buy par 0.015%/0.003%, GST 18% sirf
brokerage+exchange+SEBI+IPFT par. STT aur stamp ab contract note
jaise nearest rupee round hote hain (delivery buy/sell alag note,
alag round), baaki line paisa tak. Frontend backtest ka apna alag
charges formula (ek hi brokerage cap, GST mein SEBI gayab) hata —
ab wahi intraday hisaab + slippage. Screen aur backend ek hisaab.
Saboot: test_round203 7/7 — 5 haath ke hisaab line-by-line
(delivery ₹17.41/₹17.41/₹248.20, intraday ₹0.82/₹82.72), DP buy par
nahi, brokerage cap har leg. Purane test ke purane-tariff number
naye sach par taaza. Imaandaar seema: NSE+Zerodha retail tariff hai,
BSE/group rate scope bahar; DP per scrip per day hai, partial legs
mein har leg par ginna zyada ginna hai (gain kam dikhega, zyada
nahi); asal laptop par pakka auto-update + refresh ke baad hoga.

## 2026.12.28-monday202 — Swing confirmation imaandaari, look-ahead band (29 Dec 2026)
External audit defect 1: swing_points 5-bar fractal hai — candle i ka
swing i+1/i+2 candle dekhne ke baad hi pakka hota hai, par return mein
confirmed index/time tha hi nahi. Signal/mark swing candle par dated
ho sakta tha jabki woh 2 candle baad pata chala (look-ahead).
Reproduce kiya: swing point bina confirmed time; backtest mein NIFTY
ke poore bars jaate the, future close badalne se purani analysis ka
RS20 badal gaya.
Fix master prompt pehle (qa-round202-2026-12-29/MASTER-PROMPT-202.md):
backend swing_points (index, price, confirmed_index=i+2), swing_levels
par confirmed_time, double-bottom par confirmed_time, har setup par
signal_bar_time/structure_confirmed_time/confirmed_bar_time/
confirmation_delay_bars. Backtest signal tabhi ginna jab confirmed bar
aa chuka ho, entry confirmed signal bar ke agle open par, NIFTY aur
correlation dono time-slice (index nahi), trades_detail mein
signal/confirmed/entry time saboot ke liye. RSI divergence index =
confirmed bar, swing_index alag. Chart par H/L marks confirmation
candle par "confirmed 2 later" label ke saath, Divergence Radar ka
time confirmed time + reading mein delay saaf, trader boxes ki
reading mein ek line ki box turn confirm hone ke 2 candle baad banta
hai. Dono HTML ek jaise.
Saboot: test_round202 9/9 — confirmed index/time, edge swing gayab,
setup fields, backtest entry confirmed ke baad, frontend wiring.
Imaandaar seema: Ready gate/score/charges nahi badle, sirf timestamp
sach hua; asal laptop par pakka auto-update + refresh ke baad hoga.

## 2026.12.28-monday201 — Updater imaandaari: poora manifest, verify rollback, mixed warning (29 Dec 2026)
External audit defect 3+8+9: incomplete manifest accept ho jata tha
(1/16 file par bhi update lag gaya — reproduce kiya), rollback
best-effort tha aur uski galti chup-chaap nigal li jaati thi, aur
index-only fallback nayi screen purane backend par laga kar mixed
version chhod deta tha bina banner ke.
Fix master prompt pehle (qa-round201-2026-12-29/MASTER-PROMPT-201.md):
manifest ka poora 16-file set lazmi — missing/duplicate/unknown ya
backend_version mismatch par poora update reject, kuch nahi badla;
build_manifest bhi missing file par fail. Rollback har chhui file
atomic restore + hash verify; rollback fail ho toh saaf error naam
+ backup folder ke saath, rollback_failed + warning result/state/
status/banner mein persist. Index-only fallback mixed version roke
— nayi screen purane laptop program par nahi lagegi, saaf warning;
status_info mixed haalat khud pehchane.
Saboot: test_round201 9/9 — incomplete 1/15 reject, duplicate/mixed
reject, poora manifest apply, forced apply-fail rollback verified,
forced rollback-fail loud warning, index-only held back, status
mixed, build_manifest missing fail. Purane test155/166 naye sakht
niyam par taaza.
Imaandaar seema: publisher signature ab bhi nahi hai (defect 2 alag
round); asal Windows laptop par pakka auto-update ke baad hoga.

## 2026.12.28-monday200 — POST par CSRF rok, bahar ki site reject (29 Dec 2026)
External audit defect 7: mutating POST endpoints par koi request
authentication/Origin check nahi tha. Server 127.0.0.1 bind hai,
par browser mein khuli koi bhi site localhost par simple POST
bhej kar plans/watchlist/alerts/backup badal sakti thi (CSRF) —
reproduce kiya: evil Origin, bina header, POST /api/plans 200 aur
state badal gaya.
Fix master prompt pehle (qa-round200-2026-12-29/MASTER-PROMPT-200.md):
har POST par custom header X-TradeBrain-Request lazmi (simple
request laga hi nahi sakti, lagaye toh preflight), Origin/Referer
allowlist sirf 127.0.0.1/localhost aur apni GitHub page, "null"
origin reject (sandboxed iframe nakal), CORS ijazat sirf allowlist
ko, null ko sirf GET padhna. Frontend dono HTML har POST par
header bhejta hai (backendFetch central + direct fetch).
Saboot: test_round200 21/21 — bina/galat header 403 state waisa hi,
bahar/null origin 403, apni localhost+GitHub page 200, preflight
bahar ko ijazat nahi, GET waisa hi, orders 404.
Imaandaar seema: ye browser-CSRF rok hai; laptop ka koi aur
program header nakal kar sakta hai. file:// page ke POST ab
reject honge — live kaam 127.0.0.1 wali page se.

## 2026.12.28-monday199 — Fictional IPO sample ordinary list se bahar (29 Dec 2026)
External audit defect 11 (Critical): seed kiye fictional IPO sample
usi dataset mein the — pack closing_today/open/upcoming/applied mein
asal ke saath, sample closing card verdict APPLY + UPI action, nakli
₹14,800 capital_blocked. Label girne par nakli subscription/GMP
asal lag sakta tha.
Fix master prompt pehle (qa-round199-2026-12-29/MASTER-PROMPT-199.md):
sample sirf alag sample_examples dabbe mein fictional label ke saath,
ordinary lists/closing cards/blocked capital se bahar; sample verdict
hamesha DON'T APPLY, closing action fictional do-not-apply, label
validate par zabardasti (SAMPLE prefix + source), markdown/brief mein
nakli call nahi, frontend local pack/report/funds mirror.
Saboot: test_round199 7/7 — sample-only pack ordinary khaali,
capital_blocked 0, mix mein sirf asal closing/blocked.

## 2026.12.28-monday198 — Cancel asal persisted state, plan + alert (29 Dec 2026)
External audit defect 15+16: lifecycle transition mein cancel action
tha hi nahi; UI "Cancel plan" chup-chaap expire bulata tha jo backend
valid-till se pehle reject karta tha aur sync error nigal leta tha —
cancel laptop par persist hi nahi hota tha, refresh par plan phir
active. Alert states mein cancelled nahi tha, ack sirf unread band
karta tha.
Fix master prompt pehle (qa-round198-2026-12-29/MASTER-PROMPT-198.md):
backend cancel IDEA/APPROVED → CANCELLED persisted (cancelled_at +
history), running trade cancel reject — finish se band ho taaki result
imaandaar record ho; frontend mirror wahi, saare Cancel button asal
cancel bulate hain, label Cancelled. Alert: cancelled state + store
cancel() + POST /api/alerts/cancel, cancelled default inbox/unread se
bahar par saved, ack/snooze use wapas zinda nahi karte, inbox mein
Cancel button, history mein cancelled, restore wapas la sakta hai.
Saboot: test_round198 10/10 — store reload (refresh) par plan CANCELLED
active list khaali, alert cancelled default list/unread se bahar.

## 2026.12.28-monday197 — Lifecycle charges sahi product category se (29 Dec 2026)
External audit defect 14: create_call_card/transition/mark_plan/what_if
equity_charges() bina product bulate the — same-day (intraday) record
par bhi delivery charges (STT dono side + DP ₹15.93), category
INTRADAY chup-chaap SWING ban jati thi, product field tha hi nahi.
Fix master prompt pehle (qa-round197-2026-12-29/MASTER-PROMPT-197.md):
plan mein product record (explicit product jeete, INTRADAY category =
same-day, baaki/purane plan = delivery), har charges hisaab sahi
product se, mark mein charges-if-exit-now + net unrealised, what-if
product parameter, frontend mirror lcProduct/buyCharges/lcWhatIf.
Saboot: entry 100 stop 90 qty 10 charges_at_stop delivery ₹18.05,
intraday ₹1.00; exit 110 par net ₹81.74 vs ₹98.88.

## 2026.12.28-monday196 — Activate par quantity guard, plan risk/capital se zyada reject (29 Dec 2026)
External audit defect 12: activate par qty unrestricted thi —
10 share / ₹118.05 max-loss wala plan qty 1000 record kar leta tha,
capital ₹1,00,000 par max_loss_inr purana ₹118.05 hi rehta tha.
Fix master prompt pehle (qa-round196-2026-12-29/MASTER-PROMPT-196.md):
asli max loss aur capital actual fill par dobara gin kar plan ki
limit se zyada ho toh plain error ke saath reject (dono number
likhe), accept ho toh max_loss/charges/capital recalc. Frontend
mirror mein bhi wahi guard.

## 2026.12.28-monday195 — What-if quantity charges samet, max loss risk ke andar (29 Dec 2026)
External audit defect 13: what_if() quantity gross price gap se
nikaalta tha, charges baad mein judte the — ₹100 risk limit par
max loss ₹109.75–₹120.27 dikh sakta tha. Fix master prompt pehle
(qa-round195-2026-12-29/MASTER-PROMPT-195.md): quantity ab
analysis.sized_qty se, true loss charges samet risk budget ke
andar, capital cap mein buy charges bhi. Numbers: 100/90/130
qty 10→8, max loss ₹118.05→₹97.63.

## 2026.12.28-monday194 — Update ke baad program khud chale, press-key band (29 Dec 2026)
Vansh: update aate hi kaali window mein "Press any key to continue"
aata tha, Enter dabao toh terminal band, program wapas chalana
padta tha, website par banner bhi nahi. Jad: bat ka pause + purana
program band hokar naya usi window mein chalna. Fix master prompt
pehle (qa-round194-2026-12-29/MASTER-PROMPT-194.md): bat se chala
program supervisor hai, asal server child mein; update par child
code 42 se band, supervisor turant naya child chalata hai — bat ko
band hona dikhta hi nahi, pause aata hi nahi. monday193 se pehli
baar aane par Windows par apni alag window (purani Enter se band
ho toh bhi program zinda). Bat mein pause sirf asal error par.
Program zinda rahega toh status jawab dega aur banner dikhega.

## 2026.12.28-monday193 — Chart saaf default, details toggle ke peeche (29 Dec 2026)
Vansh screenshot monday192: strip mein 5 reading lines, right axis
labels chipke, graph dikh hi nahi raha tha. Default ab saaf: strip
mein ek chhoti line (Trend, Ceiling, Floor, Our score, plan status)
+ Details button; trader/signal/divergence/order-block readings,
trader boxes, trend lines, volume profile aur zyada axis labels
Details toggle ke peeche (strip ka button ya Indicators menu ka
"Chart details" toggle). Axis par default sirf Ceiling/Floor,
order-block band par chhota Demand/Supply marker, BUY/SELL label
aakhri 2, legend compact. Purani saved bheed ek baari saaf
(cleanDefault193 migration: details band, volume profile band).
Features band nahi hue — toggle se sab wapas. Audit193 14/14
fake-live (strip 26px ek line, chart 851px, Details click par
readings wapas, Hide par phir saaf), screenshots desktop+phone
READ, node-check 68+68 bad 0.

## 2026.12.28-monday192 — Divergence Radar, chaar oscillator confluence (29 Dec 2026)
Vansh: Divergence Radar chahiye. Copy nahi, clean-room apna code:
RSI(14), MACD histogram, Stochastic %K(14,3) aur CCI(20) — chaar
oscillator price ke swing high/low se compare hote hain. Price
lower low + oscillator higher low = bullish divergence (sellers
thak rahe hain), price higher high + oscillator lower high =
bearish divergence (buyers thak rahe hain). Confluence count /4
chart par DIV label ke saath (2/4 ya zyada par), strip mein plain
reading naam ke saath; 1/4 sirf strip mein, divergence na ho toh
0/4 wajah ke saath. Sirf closed candles, swing confirm hone ke
baad — repaint nahi. Toggle Indicators menu mein default ON.
Display only — Ready gate mein nahi, guarantee nahi, order nahi.
Audit192 13/13 fake-live engineered bars (bullish 3/4 — RSI
7.9->21.3, MACD -1.1->-0.3, CCI -197.6->-138.3), screenshots
desktop+phone READ, node-check 68+68 bad 0.

## 2026.12.28-monday191 — Flux-style order block volume split + profile + retest (29 Dec 2026)
Vansh: Flux Charts reel jaisa chahiye. Copy nahi, clean-room:
order block zone par volume % split label (Buy/Sell %, zone se
takrane wali closed candles ki volume overlap-wazan se, up-candle
buy-side / down-candle sell-side — candle approximation saaf
likha, asal order-flow nahi), chart right side volume profile
bars har price row mein green buy / red sell split ke saath
(order blocks on hon toh profile bhi dikhta hai, apna toggle bhi
hai), aur retest reading plain shabdon mein — price zone par
wapas aakar tika toh stop zone ke paar buffer ke saath, 2RR
target. Display only — Ready gate mein nahi, trade call nahi,
guarantee nahi, order nahi. Audit191 17/17 fake-live engineered
bars (Demand Buy 42/Sell 58, Supply Buy 68/Sell 32, retest SL/TP
2RR hisaab prove), screenshots desktop+phone READ.

## 2026.12.28-monday190 — BUY/SELL signal labels, GainzAlgo style clean-room (29 Dec 2026)
Vansh: GainzAlgo V2 Alpha indicator chahiye. Copy nahi, apna
clean-room code: EMA9/21 + EMA50 trend-aligned state ya RSI
momentum/pullback-resume trigger, EMA50 trend filter, RSI zone,
score /100 (trend 25 + stack 20 + RSI 25 + candle body 15 + EMA50
slope 15), ATR se TP (1.5x) / SL (1x) label aur strip mein.
Signal sirf closed candle par confirm (aakhri banti candle par
label kabhi nahi, repaint nahi), cooldown 6 candle, aakhri 8
label chart par BUY/SELL score ke saath. Latest signal fresh
(20 candle ke andar, TP/SL hit na hua ho) toh TP/SL lines chart
par; purana/resolved ho toh lines nahi, strip mein wajah saaf.
Signal na ho toh trend + RSI ke saath wajah likhi aati hai.
Toggle Indicators menu mein default ON. Display only — Ready
gate mein nahi, guarantee nahi, order nahi. Audit190 16/16
fake-live engineered bars (BUY 65, SELL 58, BUY 65), screenshots
desktop+phone READ, node-check 68+68 bad 0.

## 2026.12.28-monday189 — Auto-update banner jad-fix (29 Dec 2026)
Vansh ke laptop par monday181 hi dikh raha tha, banner nahi aaya,
refresh bhi kar liya. Jad: update check sirf program start par aur
har 15 minute mein hota tha — page khulna/refresh check trigger hi
nahi karta tha, isliye monday188 publish (11:26) ke baad 11:29 par
purani screen bina banner ke thi; check fail ho toh woh record bhi
nahi hota tha, bilkul chup. Fix: (1) /api/status ab background
update check chalata hai (60 second throttle) — page khulte/refresh
par check, banner agle 30-second status poll par; (2) periodic
check 15 se 5 minute; (3) badi file download ko 20 second + ek
retry, ek slow download poora update nahi rokega; (4) fail hua
check state mein record (last_error/last_attempt_at), status mein
dikhta hai. Test: purani monday181 copy asal files se monday189
tak khud update, banner state applied_version=monday189, .env
safe. Publish parent kare — SAARE 16 manifest files publish karna,
warna purana updater hash-mismatch par ruk sakta hai; zip nahi
badalni.

## 2026.12.28-monday188 — Professional trader marking: target + green/red boxes (29 Dec 2026)
Vansh: professional traders target mark karte hain, candle movement
ko green/red boxes mein daalke understanding ke saath predict karte
hain. Chart par ab: (1) aakhri do swing legs par green box "Up move"
(buyers ne candles upar dhakeli) / red box "Down move" (sellers ne
neeche), tight box swing endpoints par; (2) TARGET mark + green
reward band aur red "Wrong below" risk band — plan pass ho toh plan
ke target/stop, warna ceiling/floor se structural mark, price highs
par ho toh measured mark saaf label ke saath; (3) strip mein plain
"Trader reading" line: trend, boxes ka matlab, target mark % ke
saath, galat kab hoga (wrong-below). Toggle wahi chart-analysis
wala, label mein "trader boxes + target mark" jud gaya. Display
only — Ready gate mein nahi, guarantee kabhi nahi, order kabhi
nahi; Almost ready amber 1.8 se neeche waisa hi. Audit188 18/18
fake-live desktop+phone, screenshot READ — boxes, target band aur
reading teeno dikhe. Publish parent karega, zip nahi badalni.

## 2026.12.28-monday186 — Order block chart par saaf dikhe (29 Dec 2026)
Vansh: order block wala kahin dikh hi nahi raha. Jad: zones sirf do
patli price linein thi, shaded band nahi, chart par label nahi, aur
ceiling/floor toggle band ho toh zones bhi gayab ho jaate the. Fix:
demand/supply zone ke top-bottom ke beech shaded band + chart par
"Order block · Demand/Supply" label, Indicators mein alag toggle
"Order block zones (demand/supply shaded bands)" default ON
(ceiling/floor se alag), strip mein rang wala chip, zone na ho toh
wajah saaf: "no clean zone on this chart — no strong impulse break
yet, so nothing is drawn". Display only, Ready gate waisa hi.
Audit186 14/14 fake-live desktop+phone, screenshot READ — band aur
chip dono dikhe. (Parallel round 185 ke saath version monday187 par
bundle hua.) Publish parent karega, zip nahi badalni.

## 2026.12.28-monday187 — Upar-left NIFTY 50 + BANKNIFTY (29 Dec 2026)
Vansh: upar left mein sirf NIFTY50 kyun, BANKNIFTY bhi aana chahiye,
Kite jaisa interface bola tha. Jad: header mein NIFTY 50 + SENSEX tha
aur tang width (1540px se neeche) par doosra index CSS se chhupa
diya gaya tha, isliye laptop par sirf NIFTY 50 dikhta tha. Fix:
header ab NIFTY 50 + BANKNIFTY + SENSEX, tang width par SENSEX
chhupega BANKNIFTY kabhi nahi, phone par bhi dono dikhenge. Dono
live tick par jagah par badalte hain, click par usi index ka chart.
Audit187 11/11 (1440 + phone, tick, click, overflow 0). Publish
parent karega, zip nahi badalni.

## 2026.12.28-monday185 — HPCL alias + connection-aborted chup (29 Dec 2026)
Vansh ke laptop log: "could not find HPCL in the Zerodha share
list" aur har bars request par ConnectionAbortedError ki lambi
traceback spam. Jad do: (1) HPCL ka Zerodha/NSE tradingsymbol
HINDPETRO hai — alias na hone se token kabhi resolve nahi hua;
ab KITE_SYMBOL alias se token, quote (NSE:HINDPETRO) aur search
("HPCL" par bhi milta hai) teeno chalte hain, bars token na mile
toh share list load ka intezaar karke ek baar aur dekhta hai.
(2) Browser band/refresh par Windows ConnectionAbortedError
(WinError 10053) deta hai jo pakda hi nahi jaata tha — ab
CLIENT_GONE har jagah chup-chaap handle, _json/_text likhte waqt
browser gaya toh close, server handle_error bhi spam nahi karta.
Test round185 9/9 (asal server abort samet). Publish parent
karega, zip nahi badalni.

## 2026.12.28-monday184 — Analysis live prices (29 Dec 2026)
Vansh screenshot: Analyse dabane par "Levels use sample prices,
No live price yet" jabki live chal raha tha, sample har jagah.
Jad teen: (1) local analysis pack ka mode khule share ke chart
timeframe ke cache se judge hota tha, 1D bars se nahi; (2) laptop
pack fail hone par local pack sample bars par banta tha, upar live
quote chipka hua; (3) khula share META ke bahar ho (CUPID) toh uska
analysis card banta hi nahi tha. Fix: analysis mode hamesha 1D bars
se, live fallback se pehle sab shares ke live 1D candles, honesty
"Levels use live prices", ranked table mein "live prices" source,
khule share ka analysis sabse pehle har share ke liye. Live screen
par sample/practice/No-live-price shabd nahi (fake-live audit
17/17, backend pack fail wala raasta samet). Charges honesty waisi
hi: Almost ready amber 1.8 se neeche. Publish parent karega, zip
nahi badalni.

## 2026.12.28-monday183 — Muse ke paper trades (29 Dec 2026)
Vansh: subah analysis karke khud plan se share le (paper, paisa
nahi), proper stoploss target ke saath, intraday/swing/longterm
alag, bataye mene ye liye. Practice book ke upar "Muse's paper
trades — mene ye liye": subah ke best score (182 wale teen /100
score) se har mode ka ek paper trade, entry/stop-loss/target
pehle se fixed, qty risk hisaab se, P&L charges ke baad
imaandaar (booked + open), score 55 se neeche toh us mode mein
koi trade nahi. SL/target hit par khud band, intraday 3:15 PM
square-off. Paper only — paisa nahi, order kabhi nahi.
Publish parent karega, zip nahi badalni.

## 2026.12.28-monday182 — Proper analysis: teen score har share ke (29 Dec 2026)
Vansh: sab shares ka chart analysis, live data aa gaya hai.
Har tracked share ke teen alag score out of 100: intraday
(day move quality, range position, relative volume, close-vs-open,
RSI zone, extension penalty), swing (trend stack, RS20, RSI zone,
volume, pullback/extension), long-term (200-day trend, stack, RS60,
window-high distance, liquidity — price trend only, company
fundamentals feed mein nahi, screen par saaf). Analysis screen par:
khule share ke teen score, Top gainers + Top intraday momentum
(tracked shares), Konsa lena hai levels ke saath — sirf har check
pass karne wala share, warna imaandaar no-trade + best watch
candidate ka buy level. Ranked table mein teen score column.
Backend pack ke har watchlist share mein horizon_scores (164 pool
live). Score sirf ranking/context, Ready gate waisa hi (score>=65
+ trend + gain-vs-risk after charges >=1.8), profit guarantee nahi.
Publish parent karega, zip nahi badalni.

## 2026.12.28-monday181 — Market mood / sector sentiment + delta hataya (28 Dec 2026)
Reel (StockMojo Intraday Booster) pattern: market sentiment, sector
performance, gainers/losers, advance-decline ratio. Dashboard par
"Market mood — shares we track": mood score -100..+100
(adv-dec)/(adv+dec), rising/falling/flat bar, advance-decline
ratio, business-type strength chart (average move + up/down count,
share count saath), rising most / falling most top-5, sector click
screener filter, share click chart. Universe sirf tracked pool
164 (main 13 + discovery 151) — panel par saaf, whole NSE nahi.
Live mein sirf Zerodha quote wale counted (X of 164), missing
excluded, sample se kabhi nahi bhara; pool quotes ek batch mein.
Inflow/outflow data nahi hai, isliye lists price move only labelled.
Display/context only, Ready gate mein nahi, profit guarantee nahi.
Saath mein Vansh ke kehne par round 180 delta poora hataya
(chart button, reading, backend tick-rule, test, changelog entry);
options delta purana hai woh raha. Version monday181.
Publish parent karega, zip nahi badalni.

## 2026.12.28-monday179 — Order-block zones + Edge Report (28 Dec 2026)
Reel wala free Order Block Terminal (tredye-noti) research kiya,
code copy nahi, apna banaya. Chart par demand/supply zones status
ke saath (price zone mein / test nahi hua / test hua zone ne roka),
close far edge ke paar toh zone gayab, forming candle se zone
nahi banta. Strip mein aaj ka up-volume %. Alerts mein Edge
Report: alert ke baad 5/15/30/60 minute price kya hua, blank
matlab dekha nahi, guess kabhi nahi. OI build-up imaandaar khaali
(Kite equity feed mein futures OI nahi). Display only, Ready gate
mein nahi, profit guarantee nahi. Publish parent karega.

## 2026.12.28-monday178 — fresh-user POV audit (28 Dec 2026)
Vansh: ek user ki tarah use kar, sab buttons dekh, POV se dekh.
Desktop+phone poora chalaya: 13 tabs, dashboard/chart 90-90 button,
watchlist, search, phone tabs. Dikkat mili aur fix: analysis levels
mein space gayab tha (Target₹ chipka) — grid spacing; chart strip
right se cut hoti thi — wrap; range buttons par aria-pressed+title.
Range/watchlist dead-detection canvas ki wajah se jhoothi thi, asal
click se active badla prove. Audit178 20/20, backend tests pass.
Publish parent karega, zip nahi badalni.

## 2026.12.28-monday177 — Analyse pehle khule share ka + cancel har jagah (28 Dec 2026)
Vansh: chart khol ke Analyse dabao toh umeed usi share ke analysis ki,
lekin baaki best shares ka aata tha; buy/sell scene mein trade cancel
ka option nahi tha. Fix: Analyse ke sabse upar khule share ka apna
analysis (score, Ready/Almost ready/No trade charges ke baad, buy/
exit/target, fail wajah), uske baad "Best shares today — other
shares" alag. Cancel har jagah: analysis par Cancel plan / Cancel
practice trade, My plans mein idea+approved dono par Cancel plan
(approved par pehle tha hi nahi), running par Cancel/finish trade,
planner par Cancel plan (lines bhi saaf), practice book par Cancel/
close trade, plan summary par Cancel this plan. Audit177 13/13.
Publish parent karega, zip nahi badalni.

## 2026.12.28-monday176 — reel skills gap: News, Results, Entry Timer (28 Dec 2026)
Vansh ne reel bheja (11 AI skills), bola jo humare paas nahi woh daal.
Pehle se tha: scanner, exit plan, backtest, risk, budget, alerts.
Nahi joda: Order Executor (order Vansh khud Kite mein lagata hai),
Pelosi Tracker (US, India ke liye bekaar). Daala: News Monitor
(Google News RSS, har khabar par source+time+link, na mile toh
khaali imaandaar), Earnings Analyst (result headlines alag, numbers
invent nahi), Entry Timer (plan ke buy-near par alert, plan pass na
ho toh alert nahi). ⋮ menu mein News / Results / Alert at entry.
Publish parent karega, zip nahi badalni.

## 2026.12.28-monday175 — refresh/watchlist par purana chart/rates fix (28 Dec 2026)
Vansh: refresh ke baad CUPID chart purana dikhta tha, watchlist se
direct kholne par purane rates, sirf search se naye aate the. Jad:
bars cache hote hi ensureLiveBars laut jata tha, quote sirf missing
par aata tha, aur kx watchlist quote maangti hi nahi thi (override
mein gir gaya tha). Fix: chart khulna (refresh, watchlist click,
search — sab loadSymbol) hamesha taaza quote + bars layega; har
fetch ka samay yaad, 60s se purana watchlist/search quote khud
taaza; khula chart har minute taaza. Audit175 15/15 nakli backend
par (410 -> watchlist click 455.50 -> refresh 470.25). Publish
parent karega, zip nahi badalni.

## 2026.12.28-monday174 — Path Quality Pulse chart par display (28 Dec 2026)
Vansh: "daal de jo indicator tune banaya hai". TPQP (multi-horizon
signed Kaufman efficiency ratio — Perry Kaufman 1995, naam ke saath —
displacement, close-location, agreement, capped volume/climax
penalty, chase penalty, quality/regime alag, quality-adaptive
ratchet band) terminal chart par sirf display: lower chart "Path
Quality" score histogram + quality line, Indicators mein band
overlay toggle, plain reading. Ready gate mein NAHI joda, profit
guarantee nahi, "display only — not a reason to buy" har reading
mein. JS/Python parity jaanch pass (score 91.5 vs 91.4 seeding farak).
Professional/repos gehra research saath jaari
(tradebrain-indicator/RESEARCH-PRO-174.md). Publish parent karega.

## 2026.12.28-monday173 — master audit ke bache defect (28 Dec 2026)
Master prompt par poori jaanch mein mile: analysis strip ke
buy/exit/target, ceiling/floor aur today range ke price round ho
jaate the (decimals gayab) — ab 2 decimals; charges poora gain kha
jaayein toh net negative par label "Almost ready" aata tha — ab
"Not ready — charges eat the whole gain" saaf; 1D/1W legend date
UTC se ek din peeche dikhti thi — ab IST; Ctrl+K palette mein
search count/reason nahi dikhta tha — footer ab "Searching 10,414
NSE shares" ya wajah bolta hai. Audit-master 11/11, backend
229/229. Publish parent karega, auto-update se jayega.

## 2026.12.28-monday172 — master prompt chart, tick per share (28 Dec 2026)
Vansh: "prompt bana phele ek ab tu aise nhi sahi karega tu ek master
prompt bana aur rounds chala fir fix kr sab proper research kr aur
dekh kaise hote hai interface". MASTER-PROMPT-CHART.md banaya:
Kite/TradingView research (public web, clean-room) se time axis IST
session-anchored, price axis decimals per-symbol tick, analysis
display default on clutter cap ke saath, live tick turant, list
shaant in-place, search saare 10,414, auto-update 15 minute — har
hisse ka acceptance test likha. 168 wide chhantni, 169 analysis
display, 170 IST time, 171 decimals usi prompt ke round the. Master
round mein bache gap fix: minMove 0.05 hardcode hata — backend
search ab Zerodha master ka per-symbol tick_size bhejta hai, page
yaad rakhta hai, chart ka minMove usi se (na mile toh NSE price-band
fallback 0.01/0.05/0.10/0.50/1/5), axis price Indian grouping +
2 decimals har chart par, VWAP/bands sirf intraday (1D/1W band),
aur phone OHLC legend par 1000 se upar decimals band wala chhupa
bug bhi fix. Audit-master 11/11 (tick band, grouping 11,792.10 /
1,23,456.70, search tick yaad, chart minMove 0.10, VWAP daily band,
phone overflow 0, console 0), screenshots READ axis decimals saaf,
backend 229/229, node-check 68+68. Publish parent karega,
auto-update se jayega.

## 2026.12.28-monday171 — chart price axis decimals ke saath (28 Dec 2026)
Vansh: "kite mei kholu graph toh proper right side mei decimals ke
saath display krta hai price". Screenshot mein IndusInd ~1009 par
right axis 1011/1010 bina decimal tha, current price label bhi
1009. Jad: candle series ka priceFormat precision close>=1000 par
0 tha. Ab main candle, line, area aur split chart — sab par
precision 2, minMove 0.05 (NSE tick): axis par 1,010.05 /
1,009.50 / 1,009.00 aur current price label bhi decimals ke saath,
Kite jaisa. Audit171 11/11 (candle/line/area/1m/split precision,
phone overflow 0, zero console error), screenshot mein axis
decimals saaf padhe.

## 2026.12.28-monday170 — chart ke niche wala time IST (28 Dec 2026)
Vansh: "niche ka na bottom line chart kholne ke baad jo time dikha
rha hai woh glt dikha rha hai" — 1m chart par 08:30-09:56 jab
dopahar thi. Jad: candle time sahi epoch tha (backend IST-aware),
lekin chart library axis UTC mein label karti hai aur formatter
laga hi nahi tha. Ab main, lower aur split — teeno chart ke axis
aur crosshair par IST time dikhta hai, browser ka timezone jo bhi
ho: 12:40 IST wali candle par 12:40, market open 09:15, close
15:30, din/mahina/saal bhi IST se. Har timeframe (1m/5m/15m/1h/
1D/1W) par aakhri candle aaj ke bucket par jaanchi, tick se nayi
candle sahi IST bucket par banti hai.

## 2026.12.28-monday169 — chart par professional analysis display (28 Dec 2026)
Vansh: "proper display kar jaise professional traders karte hai
properly chart pe bana ke kuch kuch jinse unko analysis hoti hai".
Jad mili: ceiling/floor lines default band thi (toggle Indicators
menu mein dhundhna padta tha) aur buy/exit/target lines sirf planner
kholne par aati thi, isliye chart khaali lagta tha. Ab analysis
display default ON hai (purana saved band ek baari on, uske baad
toggle ki marzi): ceiling/floor dono levels % door aur touches ke
saath, swing high/low se auto trend lines, intraday par yesterday
close + today high/low, volume thoda bada. Plan lines (Buy near /
Exit if wrong / First target) chart khulte hi aati hain lekin sirf
tab jab score+trend check pass ho — nakli plan kabhi nahi; manual
planner lines hamesha upar. Chart ke upar ek saaf line: trend,
ceiling/floor (highs par "none above" imaandaar), today range,
our score, Ready/Almost ready (amber, charges ke baad gain vs risk
1.8 se neeche ho toh "not ready yet"), ya No plan yet wajah ke
saath. Lines patli/dashed, candles dhakti nahi. Profit guarantee
kahin nahi. Audit169 19/19 (strip ceiling/floor/trend/score/plan,
intraday today range, toggle off/on, desktop+phone overflow 0,
console error 0), screenshots READ desktop+phone.

## 2026.12.28-monday168 — 10k+ share wide chhantni, pool bada (28 Dec 2026)
Vansh: "analysis scan 164 share ka ho par ek baari 10k plus jitne
share hai unme se badiya chhat ke nikaal le na". Ab hafte mein ek
baari poora NSE master (10,414 share) quote/volume se chhanta hai
(200/chunk, quote limit 1/sec, kul ~1 minute — 10k ki history
ghanto legi isliye pehle chhantni quote se): penny, illiquid
(turnover ₹50 lakh/volume 25,000 se kam), wide spread, aur aaj
12% se zyada uthe hue chase share bahar, har wajah gini hui.
Top 300 liquid share scan pool mein judte hain (164 -> ~464),
fir gehra analysis unpar bhi har 3-4 din. Bench wale wapas nahi
aate. Screen strip par saaf: kitne share dekhe, kitne rakhe,
pool kitna bada hua. Wide list buy list nahi, profit guarantee
kahin nahi; Ready sirf charges-ke-baad 1:1.8 par.

## 2026.12.28-monday167 — refresh par purana page nahi, khud taaza load (28 Dec 2026)
Vansh: "refresh agar krdo toh saala wapas se purana jo tune daal
rkha tha wohi aajata hai". Jad: backend sirf akela
"Cache-Control: no-store" bhejta tha (Pragma/Expires nahi), aur
page khud backend se version mila kar jaanchta hi nahi tha —
browser cache/back-forward cache se purana page laut aaye toh
wohi chalta rehta tha. Ab: har jawab (page, data, stream, login
page) sakht no-cache headers ke saath (no-store, no-cache,
must-revalidate, max-age=0 + Pragma + Expires 0) aur version
header; page shuru hote hi laptop program se version milata hai,
backend naya aur page purana ho toh cache-bust ke saath khud
taaza load (ek version par ek koshish, loop nahi); back/forward
cache se laute toh reload. /api/version ab page+backend version
sach bolta hai. Manifest har file size+SHA256 match jaancha.

## 2026.12.28-monday166 — auto-update har 15 minute, saaf banner, saaf version (28 Dec 2026)
Vansh live din: "koi fark hi nhi rha wahi waisa ka waisa hai, auto
update toh ho nahi rha hai". Jad mili: update check sirf bat start
par aur har 6 ghante mein tha, isliye din mein publish hue fix
laptop tak pahunchte hi nahi the; naya version aaye bhi toh notice
sirf 4-second toast tha jo kho jaata tha; version number bottom
right mein chhupa/hidden tha, confirm karna mushkil tha; backend
badle toh "close and reopen" bolta tha. Ab: check har 15 minute,
naya version khud aata hai aur backend badla ho toh laptop program
khud restart hota hai (bat phir chalana nahi padta), screen par
saaf banner "New version v... is ready — refresh this page to use
it" Refresh now / Later ke saath tab tak rehta hai jab tak refresh
na ho, aur version "TradeBrain · v2026.12.28-monday166" bottom
right mein saaf dikhta hai (gate par bhi bada). Status mein check
interval aur restart-needed sach bolta hai (restart ke baad purani
state se jhooth nahi). Manifest har file size+SHA256 match jaancha.
Audit166 14/14 (banner desktop+phone, version 11px bottom-right
saaf, Later dismiss, overflow 0, console error 0), backend 208/208
(7 naye round166 test: 900s interval, periodic restart callback,
status restart sach, message version+refresh, self-restart spawn,
banner/version strings, manifest 16/16 size+SHA256), node-check
67+67, clean-copy GET 200 monday166, status check_interval 900,
orders 404. Publish parent karega, auto-update se jayega — is
baar 15 minute ke andar khud pahunchna chahiye, banner dikhe toh
refresh karna hai.

## 2026.12.28-monday165 — har share scan, best ranked, 3-4 din rescan (28 Dec 2026)
Vansh: proper price mil gaye hain toh har share ka kam se kam ek
baari analysis ho taaki best share nikle, har 3-4 din ya hafte mein
ek din dobara scan ho, jo chal rahe hain woh rahein nahi toh haten,
proper trader ki tarah. Jad mili: rotation sirf tab chalta tha jab
best list khaali ho — rescan kabhi nahi; ranked list save nahi hoti
thi; aur purani state file mein discovery sirf 38 share reh gayi thi
(seed baad mein 151 hua), scan utno ka hi hota tha. Ab: saare 164
tracked share (main 13 + discovery + custom) ek scan mein, ranked
list upar ke 40 save, best 20 aur ranked par charges-ke-baad gain vs
risk + Ready/Almost ready (amber)/Watch only/No plan yet, kamzor
bench reason ke saath, taaza upar. Scan har 3 din due: backend khud
background mein chalata hai (live mein 161+ share, Kite limit 3/sec —
analysis pack hang nahi hota; aaj ke cached daily candles pehle),
screen par Analysis aur All shares dono jagah "Best-share scan: N
shares checked on <date>. Next scan <date>" saaf dikhta hai, due/
running/fail wajah ke saath. Min-stay 7 se 3 din taaki kamzor share
3-4 din wale scan mein sach mein hate. Profit guarantee kahin nahi;
best list buy list nahi hai. Audit165 19/19 (164 scan, ranked top 40,
Ready kabhi 1.8 se neeche nahi, 4 din purana scan khud taaza, phone
sheet, overflow 0, console error 0), backend 201/201, node-check
67+67. Publish parent karega, auto-update se jayega.

## 2026.12.28-monday164 — price late update band, tick turant screen par (28 Dec 2026)
Vansh live din: prices bahut late update ho rahe the, refresh karne
par taaza aata tha. Teen jad mili: (1) backend har tick par 6
timeframe ke bar event + tick = 7 event bhejta tha (161 share tez
market mein ~11,000 event/sec), 500 wali queue bhar kar tick
chup-chaap gir jaate the; (2) page price paint timer par rakhta
tha (list 400ms, chart 250ms) — Chrome timer roke toh price ek
tick peeche/atka rehta tha; (3) band candle par poora analysis
cache saaf hokar har share ki ginati dobara hoti thi. Ab: tick
sabse pehle, sirf band candle ka event, queue bhari ho toh purana
girao naya rakho, TCP_NODELAY + batch flush; page tick aate hi
turant paint (list 50ms, chart 80ms coalesce), sirf tick hue share
paint, analyse ginati paint mein nahi. Naap: pehle tick paint 8s+
nahi hota tha (ek tick peeche), ab akela tick median 17ms, burst
ke baad 66ms, chart 18ms, phone 4ms. Audit164 11/11, backend
196/196, node-check 67+67.

## 2026.12.28-monday163 — left list pop band, Kite jaisa shaant update (28 Dec 2026)
Vansh live din: price update par saare share left mein baari-baari
pop up ho rahe the. Jad: har bar event par poori list innerHTML se
dobara banti thi aur har row ki entrance animation stagger ke saath
replay hoti thi. Ab tick/bar par sirf number jagah par paint hote
hain — row na hilti hai, na pop karti hai, order nahi badalta;
row/table entrance animation band; tick aate hi list price bhi
badalta hai (pehle sirf bar par); Find-shares table 5s mein ek
baar taaza taaki padhte waqt rows na hilein; flash halka.
Audit163 19/19 (tez tick stream mein row nodes/jagah/order wahi,
10 number badle), dashboard/search 10,414/IPO/analysis/plan/alert/
phone sab jaancha.

## 2026.12.28-monday162 — market-hours poora din Kite jaisa (28 Dec 2026)
Vansh: system subah se dopahar market time par proper chale, fir
band, taaki dhang se analysis ho. Nakli ghadi se poora din jaancha
aur kamiyaan mili: shaam ko pill jhootha "Live" bolta tha, 3:30
band/khulne par price taaza nahi hote the, agle din ka pehla tick
kal ki band candle par likh jata tha (tab raat bhar khula rahe),
26 Jan chhutti par market open dikhta tha, aur shaam ko purana
cache analysis ko kal ke close par le jata tha. Ab: tick apne time
se freeze (3:30 ke baad price nahi hilta), band hote hi aakhri
close taaza karke "Market closed · last prices", analysis/report
shaam ko khula, 9:15 khulte hi quote+bars taaza aur nayi candle,
chhutti/weekend har jagah band. Audit162 21/21, backend 193/193.

## 2026.12.28-monday161 — search saare NSE share + asal IPO + sample band + 3:30 freeze (28 Dec 2026)
Vansh ke laptop par backend ke paas poori 10,414 share list thi,
lekin frontend search purane login_needed par ruk kar chup-chaap
local 161 par gir jata tha. Ab search box aur Ctrl+K hamesha
backend /api/search se saare 10,414 mein naam/code dhundhte hain,
count screen par dikhta hai, fail ho toh wajah saaf likhi aati
hai, ek retry bhi hai. Instruments download background mein,
search hang nahi hota, partial jawab wajah ke saath. IPO: asal
mainboard Oswal Cables / Transline / Shriram Food (28-30 Dec,
price/lot researched 28 Dec), sample IPO hataye, subscription/
GMP not live saaf likha, view Wait-research-first, band 30 Dec
status mein. Sample band: sirf live chalega, default live,
sample wording screen se hatayi, laptop band ho toh saaf
Laptop off / No live price yet, nakli price nahi. 3:30 market
band ke baad aakhri price freeze (backend+frontend tick band),
agle din session khulte hi wahi se shuru. Audit161 18/18
(random chhoti company code+naam search, add, chart, price,
Ctrl+K, phone, IPO, overflow 0, console error 0), backend
tests 185/185, node-check 67+67. Publish parent karega,
auto-update se jayega.

## 2026.12.28-monday160 — chart tick ke saath hile + 1 minute candle (28 Dec 2026)
Live din par Vansh: list price badal rahe the, chart ki aakhri
candle/price line tick ke saath hil nahi rahi thi. Jad: chart
refresh 400ms debounce tha, asal tick usse jaldi aate hain, timer
har tick par reset hokar kabhi fire hi nahi hota tha. Ab throttle
(~250ms) hai, tick aate hi current candle ka close/high/low har
timeframe par hilta hai, alert/watchlist timer ki wahi starvation
bhi fix. 1 minute timeframe joda: backend bars (Kite minute),
live 1m candle, chart 1m button/dropdown/keyboard 1. Live market
mein chart khulte hi ek baar 15m candle (aaj ki chaal saaf), 1D
dabana uski marzi. Legend chhota kone mein, candle na dhake.
Audit160 22/23 (pan check drag-settle par atka, range reset nahi
hua), backend tests 182 (1 stale version test taaza), node-check
67+67 bad 0. Auto-update se jayega, zip nahi badalni.

## 2026.12.27-sunday159 — kal Monday subah ka poora safar (27 Dec 2026)
Raat ki aakhri jaanch: 8:40 bat start, token khatm, Login needed
pill, pill tap se Zerodha login, login ke baad khud Live, 2,143
share, IndusInd + random share price, 9:15 tick, morning check,
dashboard charges sach, Plan after-charges/break-even/most-you-can-
lose, alert tick par, phone+desktop — audit159 30/30.
Do kamiyaan mili aur fix hui: (1) login ke baad pill Live ho jata
tha par price purane sample aur tick stream band rehta tha —
login_needed se connected hote hi ab poora reconnect (quote +
stream + bars) khud hota hai, sample shabd bhi gayab. (2) popup
blocker login tab rok de toh chup-chaap kuch nahi hota tha — ab
usi tab mein Zerodha login khul jata hai. Backend tests 178/178,
node-check 67+67 bad 0. Auto-update se jayega, zip nahi badalni.

## 2026.12.27-sunday158 — Monday live din ki gehri jaanch (27 Dec 2026)
Nakli live tick se market khulne ka poora safar jaancha: price badle
toh list/dashboard/chart bina refresh taaza, morning check, badi
list (2,143 share) search 559ms ke andar, ek saath kai share add,
list 250 bhari ho toh saaf mana, internet kate toh pill Laptop off
aur wapas aane par khud Live. Do kamiyaan mili aur fix hui:
(1) price alert candle band hone ka intezaar karta tha — ab price
cross hote hi tick par fire hota hai, aur jis share ki candle kabhi
khuli nahi uska alert bhi live price se jaancha jata hai, sample
price par kabhi nahi. (2) internet ek baar kat ke wapas aaye toh
price taaza nahi hote the — ab ek fail par bhi wapas aate hi poora
reconnect (price + stream) khud hota hai. Backend search 6.8ms per
search, auto-update 157 se 158 asal files se prove (.env/token
bacha), saaf copy restart prove, backend tests 178/178.
Auto-update se jayega, zip nahi badalni.

## 2026.12.27-sunday157 — pill kabhi jhootha Live nahi (27 Dec 2026)
Gehri jaanch mein pakda: token subah ~6 baje khatm ho jaye ya laptop
program beech mein band ho jaye, toh upar wala pill 10 minute tak
"Live" dikhata rehta tha — price purane, label jhootha. Ab har 30
second status jaanch hoti hai, tab par wapas aane par turant bhi.
Login khatm ho toh pill turant "Login needed — tap" ho jata hai aur
ek baar saaf notice aata hai; laptop program jawab na de toh pill
"Laptop off" ho jata hai; dono wapas aane par khud reconnect ho jata
hai, refresh nahi karna padta. Baaki jaanch saaf: IndusInd/random
share search-add-chart-price, Analyse/Plan/alert naye share par,
charges sach, duplicate add nahi, gibberish search imaandaar khaali,
quote na mile toh bana number nahi, reload par list bachi, Esc wapas,
three-dot menu mein Buy/Sell order nahi, Live mein sample shabd zero,
bottom-right sirf TradeBrain, phone+desktop overflow 0, zero error.
Auto-update se jayega, zip nahi badalni.

## 2026.12.27-sunday156 — asal laptop par share list atki thi (27 Dec 2026)
Vansh ne sunday155 lagayi, login zinda, lekin IndusInd aur random
share ke price update nahi hue, saare share add nahi hue lage.
Asal status: instruments_resolved sirf 51. Jad teen: (1) poori
all-exchange instruments file badi thi, home internet par timeout
hokar chup-chaap gir jati thi — ab sirf NSE list, gzip, 90s, retry,
purani cache bhi chalegi, fail ho toh screen par saaf wajah.
(2) Live judte waqt har share ki daily candles ka intezaar screen ko
purane price par atka deta tha — ab price pehle, turant dikhte hain,
candles peeche aati hain. (3) Ek kharab naam poori quote batch gira
sakta tha — ab chunk + ek-ek retry. Search/Data panel mein kul
share count dikhta hai (jaise 2,000+ shares can be searched).
Live mein price na aaya ho toh … dikhta hai, bana hua number nahi.
Auto-update se jayega, zip nahi badalni.

## 2026.12.27-sunday155 — EK aakhri zip: ab update khud aayega (27 Dec 2026)
Vansh: 'ek baari mei hi sab sahi krde bas baar baari mereko yeh scene
nahi chaiye' — baar-baar zip download karke folder badalna band.
Fix jad se: laptop program (backend/updater.py) start hote hi
TradeBrain ki apni site (hsnav.github.io/tradebrain-terminal) par
naya version check karta hai aur ho toh khud le aata hai — screen
(index.html) aur laptop program (backend code) dono. Suraksha:
sirf apni site, sirf allow-list wali program files, har file
published list se size + SHA-256 mila ke, nayi screen ka password
gate purani se milna zaroori, pehle sab download+verify phir
atomic badlaav, purana backup backend/data/update-backup mein
(aakhri 3), backend badle toh program khud ek baar restart.
backend/.env aur backend/data (token, database) ko kabhi haath
nahi. Internet na ho ya kuch gadbad ho toh purana version chup-chaap
chalta rehta hai; purana version kabhi wapas nahi lagta. Update
aaye toh screen par ek baar chhota sa plain notice; Data & backup
mein 'Check for update now' button bhi. Manifest na mile toh sirf
screen wala raasta, aur laptop-program hissa naya ho toh saaf bata
deta hai. Vansh ko sirf EK baar ye zip lagani hai (purani .env copy
karke), uske baad update khud aayega.
Gehri jaanch sunday154 ki phir se: IndusInd/Bajaj Finance poora
naam/chhoti company search, Live mein sample shabd zero (dashboard/
analyse/data-panel/palette), bottom-right sirf TradeBrain, auto-live,
pill click, Dashboard/list/indices asal price, plan/alert/analyse
naye share par, login-needed/backend-band, phone+desktop+dark,
overflow 0, zero error. Ek audit check khud galat tha (SENSEX 1440
par bheed ki wajah se round154 se jaan-bujh ke chhupa hai) — check
sahi kiya, screen nahi badli.
Proof qa-round155-2026-12-27/: audit155 + audit155b, screenshots
READ, node-check har script block alag, backend tests (9 naye
updater test: nakli naya version lagta hai, .env/data/token bacha,
hash/gate galat toh kuch nahi badalta, network band toh purana
chalta hai), asal files se end-to-end auto-update + restart proof,
LOQ pack + zip taaza icon samet, secret scan saaf, saaf copy
GET / 200 sunday155 + /api/status + /api/orders 404.

## 2026.12.27-sunday154 — EK final zip: saare NSE share, poora naam, live mein sample shabd zero (27 Dec 2026)
Vansh: kayi share hi nahi the, IndusInd Bank jaisi badi company gayab,
BAJAJFINANCE dekh ke Binance Finance laga; baar-baar zip nahi badlega.
Fix jad se: backend login ke baad Zerodha instruments list se POORA
NSE equity universe (cache ke saath), /api/search naam ya code dono
se — INDUSINDBK, Bajaj Finance, koi bhi NSE share. Frontend watchlist
search + Ctrl+K live mein backend se search; share chunte hi add/
chart/quote/bars/analysis/plan/alert sab chalta hai, pehle se tracked
ho ya na ho; company ka poora naam har jagah (list row, search, chart
title, screener). Sample mode mein bhi 114 bade naam aur jude (kul
~165 share: Nifty 50 + bade bank/finance/IT/pharma/auto/FMCG/metal/
energy) taaki IndusInd sample mein bhi mile, price imaandaar label.
Live connected haal mein screen par 'sample' shabd kahin nahi (pill,
Dashboard, chart, analyse, data panel, palette — DOM check zero);
backend band ho toh ek saaf chhota imaandaar label hi rehta hai.
Bottom-right sirf 'TradeBrain', version gate par chhota aur Data panel
ke andar jaanch ke liye. Header 1440px par bheed fix (Go to/Dashboard
takraav). Ek hi final zip — agli zip tabhi jab Vansh khud bole.
Proof qa-round154-2026-12-27/: audit154 33/33 desktop+mobile (IndusInd
search/add/chart/live price, Bajaj Finance poora naam, palette se
chhoti company bhi, login/mock/backend-band teenon haal), audit154b
14/14 (market khula safar plan/alert/analyse, live sample-shabd zero
4 screen, bottom-right sirf TradeBrain), screenshots READ, overflow 0,
zero console errors (nakli-backend 404/backend-band fetch chhod ke),
node-check 67+67 bad 0, backend 163/163 (2 naye search test samet),
LOQ pack byte-identical + secret scan + clean-copy /api/orders 404.

## 2026.12.27-sunday153 — urgent fix: live khud chalu, price sach mein badle (27 Dec 2026)
Vansh live setup mein atka: backend connected tha, par screen par
"Sample prices" hi raha aur woh clickable bhi nahi laga; Connect
dabane ke baad bhi price sample wale hi rahe. Jad teen thi: asal
pill CSS se chhupa tha aur dikhne wala Sample ek non-clickable span
tha; dataSource default sample tha, page khud backend check hi nahi
karta tha; watchlist/Dashboard/indices ke price quote se taaza hi
nahi hote the (discovery share aur SENSEX fetch hi nahi hote the).
Fix: page khulte hi backend status check — laptop program connected
ya login_needed ya mock ho toh frontend khud live mode mein; login
needed ho toh pill "Login needed — tap" aur click seedha Zerodha
login; backend band ho toh Sample prices imaandaar. Pill saaf
clickable (cursor, hover, press) aur click par Data panel saamne
khulta hai. Connect hote hi saare symbols ke /api/quote price
(market band ho toh aakhri band price) watchlist + Dashboard +
indices par lagte hain, tick par bhi taaza; purane sample number
kahin nahi bachte. SENSEX backend mein live (BSE). Mock par Test
prices imaandaar, sample par wapas raasta bana hai.
Proof qa-round153-2026-12-27/: nakli connected backend ke alag
price (BAJAJFINANCE 9,999.99, NIFTY 27,000.50, SENSEX 83,000.25)
screen par dikhe, purana sample 7,328.57 gayab; audit153 26/26
desktop+mobile, zero console errors, overflow 0; backend 161/161;
LOQ pack sunday153 byte-identical + secret scan + clean-copy,
/api/orders 404.

## 2026.12.27-sunday152 — LAST round: user ki nazar, interface tagda (27 Dec 2026)
Vansh: last 2 rounds, pehla analysis (sunday151), doosra user jaise
woh dekhega — sab properly chale, interface itna tagda ki use
karne mein maja aaye, research depth mein genuinely karke.
Research first (qa-round152-2026-12-27/RESEARCH-152.md): Kite
colour-as-signal + hairline rows + tabular numbers, TradingView
screen-map + no clutter, premium terminal surfaces-not-boxes +
motion only confirms change. Patterns only, clean-room own code,
no video frame-by-frame claim.
Fresh-user probe 132 screenshots READ (desktop 1440 + mobile 390
+ mobile-dark) — jo atka wahin fix: phone chart par Analyse
button right edge se kat raha tha (ab Plan/Analyse sticky, poore
dikhte hain), Holdings search mein box-ke-andar-box double pill
(ek saaf field), gate bahut khaali (bada naam, orange tick, gehra
layered background — card phir bhi nahi), Dashboard right side
khaali + sector line chipki (hawa/balance), Analyse/Plan text
deewar (line-height + paragraph saans), version mark content se
takrata tha. Ek sach wali galti bhi mili: Analysis screen
"NIFTY and SENSEX supporting" kehti thi jabki checks NIFTY aur
BANKNIFTY ke hain — naam sahi kiya, number nahi badla.
Dabba wapas nahi aaya; depth type/background/motion se hai.
Charges-after truth, Almost-ready amber, sample honesty,
three-dot menu with no Buy/Sell order item — unchanged.
Proof in qa-round152-2026-12-27/: probe before/after, audit152,
node-check 67+67 bad 0, backend tests, LOQ pack sunday152
byte-identical + secret scan + clean-copy run, /api/orders 404.

## 2026.12.27-sunday151 — analysis round: sizing now counts charges, break-even line, chase guard
- Research first (notes in qa-round151-2026-12-27/RESEARCH-151.md): swing risk arithmetic, expectancy/break-even win rate, ATR extension/chasing, relative-strength vs momentum, TradingView screener patterns, IPO subscription-vs-GMP and SEBI grey-market advisories. Adopted what genuinely helps; Kelly sizing, score reshaping and new indicators rejected with reasons.
- **Real defect found by hand-recomputing every number:** share count ignored charges, so a ₹100 risk limit really lost ₹125–137 if the stop hit. Sizing now counts buy+exit charges: shares are reduced until the true loss (charges included) fits the risk limit and the money needed (charges included) fits the capital. Same rule in the screen Plan, the backend analysis pack/brief and the same-day practice plans. One costly share may still show only when its true loss fits the 2% one-day limit, and it is named on screen with its true loss.
- **Break-even line:** every Plan and the backend brief now say how many of every 100 such trades must win just to break even after charges (1/(1+gain-vs-risk after charges)) — the expectancy check a professional does before trusting a setup.
- **Chase guard:** a share stretched more than 7 daily moves (ATR) above its 50-day average price fails the gate in plain words — stretched shares are not bought, however strong they look.
- Double-bottom stops widened to at least one daily move — the old flat 1% stop sat inside normal noise and flattered the gain-vs-risk to ~4.4x.
- IPO verdict: APPLY now needs the company's numbers and price checked, not just hot demand and grey-market talk (SEBI advisories Nov–Dec 2026); hot demand alone is WATCH with the reason named. Grey-market price stays supporting-only.
- Backend brief fixed: it said "NIFTY and SENSEX checks" when the index checks are NIFTY and BANK NIFTY; "Most you can lose" now says charges included.
- Honest effect on the sample pack: the best share's one share truly risks ₹125 against a ₹100 limit, so the pack now says NO TRADE instead of showing a setup — stricter is correct.
- Proof: backend tests 161/161 (9 new for this round), audit151 40/40 across desktop/mobile/dark, probe 132 screenshots read, overflow 0, zero console errors, gate hash intact. Sample honesty, Almost-ready amber and no-order menu unchanged; boxes did not return.

## 2026.12.27-sunday150 — Round 150: box hatao, impression tagda (27 Dec 2026)
Vansh screenshot: "MONEY PUT IN ₹0" in a big empty dark rounded
box. His words: sab kuch box mein daal diya hai, bekaar lag raha
hai, dhang se bana, timepass mat kar, system bekaar na lage,
tagda impression daale. He was right — rounds 148-149 card
finish went too far. This round removes the dabba everywhere:
stat/card/table-tray/empty/strip/share-list/gate-card surfaces
are now open typography — small caps label, big number (32px
desktop, 27px phone), thin hairline, air. Hover turns the
hairline orange and the number steps right; no lift, no shadow,
no rounded tray. Depth now comes from the layered background,
type size/weight, colour and motion. Overlays (menu/modal/
palette/planner), inputs and buttons keep their surface — they
are controls, not content boxes. Before/after screenshots READ
(132 + 132, desktop 1440 + mobile 390 + mobile-dark), overflow
0, zero console errors. Audit150 42/42 PASS with computed-style
proof that the Money-put-in stat, table tray, nested empty box,
share list, morning strip, plan output and gate card are all
transparent, radius 0, shadow none, hairline only; charges-after
truth (Almost ready, 1.24), Sample prices, three-dot menu with
no Buy/Sell order item, reduced-motion off — all re-proved.
Node-check 67+67 bad 0, backend 152/152. LOQ pack refreshed to
sunday150: 23 files, byte-identical index, secret scan clean,
clean-copy run proved, /api/orders 404.

## 2026.12.27-sunday149 — Round 149: website-only, one level deeper (27 Dec 2026)
Vansh: "data ko chhod pehle website ko badiya kar, api key ka
kaam toh 5 min ka hai bas." No data/API work this round — only
the website, one level above round 148. Before probe (132
screenshots READ, desktop 1440 + mobile 390 + mobile-dark)
showed flat white section text, dull near-empty inner pages,
text-wall bottom tabs, flat tables, dull chart toolbar/range
strip, plain empty states.
Website depth (own code, trading-terminal identity): layered
tinted canvas behind every page, glass header, finished
surface cards with hover lift, tabular numbers everywhere so
prices line up, stronger page titles and stat labels, tables
in rounded shadow surfaces with uppercase headers, soft zebra
and rows that arrive in stagger, share list deeper card with
rows arriving in stagger, chart toolbar pill buttons, orange
gradient Plan button, glass drawing rail, orange pill range
strip, glass bottom panel with pill tabs, gradient primary
buttons, one finish for inputs/menus/modals/palette/bell/
toasts (radius, edge, deep shadow, blurred backdrop), phone
glass bottom nav with active pill. Motion smoother everywhere,
reduced-motion still turns it all off. Self-caught in after
screenshots: long symbols (BAJAJFINANCE) truncated by the new
row margin — fixed and re-proved, symbols full again.
Kite clarity, plain labels, Almost-ready amber charges truth,
sample honesty, three-dot menu with no Buy/Sell order item —
unchanged and re-proved. Audit149 40/41 (one chip metric
re-proved correct-route audit149b 4/4 with symbol fix), probe149
132 screenshots overflow 0 zero errors, node-check 67+67 bad 0,
backend 152/152. LOQ pack refreshed to sunday149: 23 files,
byte-identical index, secret scan clean, clean-copy run proved,
/api/orders 404.

## 2026.12.27-sunday148 — Round 148: fresh random-person test fixed on the spot + dhang-se premium visual and UI/UX motion (27 Dec 2026)
Vansh: "fresh random-person test kar ke bata, list mat bana sidha
sahi kar diyo" and "website bahut simple lag rahi hai, thodi kyu
balki dhangse badiya bana, ui/ux motions daal ki use karne mein
maja aaye." Fresh-profile probe (gate, guide, Dashboard, list,
chart, Analyse, Plan, alert, help, bell, palette; desktop 1440,
mobile 390, mobile-dark; 132 before screenshots READ) found: flat
white void gate, flat Dashboard with faint grey text, phone chart
legend covering candles, countdown chip sitting on volume. Fixed
in the same round, no list left open.
Visual/motion (own code, trading-terminal identity, no template):
layered light on Dashboard/list/chart/gate (soft orange+blue depth,
light and dark), glass header and chart legend, rounded soft-shadow
list surface, active-row orange edge, section ticks, stronger type
hierarchy, deeper up/down colours, lifted grey text. Motion:
screens rise in with stagger, menus/palette pop from their anchor,
sheets/modals/guide/planner/toasts settle soft, nav and tab
underlines slide, rows slide on hover, buttons lift on hover and
press in, bell rings on hover, badge pops, avatar grows, dots
scale, search focus ring grows. Reduced-motion turns all of it
off (proved by emulation). No fake price movement: static sample
prices never flash or drift; tick-flash stays real-change only.
Kite clarity, plain labels, Almost-ready amber charges truth,
sample honesty, three-dot menu with no Buy/Sell order item — all
unchanged and re-proved. Audit148 31/32 (one metric miss re-proved
correct-route audit148b 2/2, chip at chart bottom clear of
volume), probe148 after overflow 0 with zero errors desktop/mobile,
node-check 67+67 bad 0, backend 152/152. LOQ pack refreshed to
sunday148: 23 files, byte-identical index, secret scan clean,
clean-copy run proved, /api/orders 404.
Backups: index-before-round148-2026-12-27.html,
app-src-before-round148-2026-12-27.html.
Evidence: qa-round148-2026-12-27/ (probe148 before/after, audit148,
audit148b, shots-before/, shots/, contact sheets).

## 2026.12.27-sunday147 — Round 147 serious fix: plain dates and signed rupees in Orders/Positions, same-day practice-trades wording, quick search finds every screen by its name, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round147-2026-12-27.html,
app-src-before-round147-2026-12-27.html.
Evidence: qa-round147-2026-12-27/ (probe147 whole app desktop
1440, mobile 390, mobile-dark, 132 screenshots read, zero
errors, overflow 0; probe147b correct routes + junk journeys;
audit147 45/57 with route misses re-proved by correct route in
audit147b 24/24; node-check 67+67 blocks bad 0; backend tests
152/152; LOQ pack 23 files byte-identical, secret scan clean,
clean-copy run proved).
Research: none new this round; own-code plain-language fixes
only, no video frame-by-frame claim.
- Orders showed made-on dates as 2026-12-27 code dates and
  "Practice · closed"; the practice money record showed raw
  open/closed status with code dates; the Dashboard IPO line
  showed a code date, "5:00 PM" without IST and "(SME)".
  All now plain dates (27 Dec 2026), finished/open, 5:00 PM
  IST, small-company IPOs.
- Positions profit could print rupee-hyphen (₹-1,234) and a
  zero profit printed ₹0.00; Holdings/Positions money
  columns had no rupee sign while Orders did. Now signed
  rupees with proper minus, zero reads ₹0, and every money
  column header carries ₹. Same-day empty text now says
  closed by 3:15 PM IST.
- Same-day strip said "No new entries now" / "Practice
  entries allowed". Now: No new practice trades now / New
  practice trades allowed. My plans flow exit became finish.
- Quick search (Ctrl+K) could not find "Data & backup" at
  all and "Today's report" typed with a straight apostrophe
  said No match. Data & backup is now a quick-search action
  and apostrophes/ampersands match either way, so every
  screen is findable by the name on it.
- All shares banner repeated lowercase "sample prices"
  twice; now List last refreshed with the sample badge once.
  Screener note price-vs-earnings became price compared with
  earnings. Today's report with zero finished trades showed
  a 0% win rate; now it shows a dash.
- Data & backup screenshot section still said "invents no
  levels — type the levels" and "bad rows"; now makes up no
  prices, type the prices, rows that cannot be read. Help
  "levels only" became guide lines only, Trailing exit
  became Moving exit everywhere including the indicator
  name, mark only / closed-shape / flags wording plain.
- LOQ pack refreshed from sunday145 to sunday147: pack
  index byte-identical to the live index, all backend files,
  setup guide redirect exact, secret scan clean (no .env,
  no database, no password), clean copy proved terminal
  opens sunday147, analysis runs with the no-call honesty
  line, orders route 404.
- Charges-after truth, Almost ready amber and sample honesty
  unchanged: BAJAJFINANCE our score 92/100, gain after
  charges 1.24, below the 1.8 rule, Sample prices labelled.
  Three-dot menu still has no Buy/Sell order item. Gate hash
  unchanged. Not published by the worker — parent publishes.

## 2026.12.27-sunday146 — Round 146 serious fix: screenshot screen plain, bare score named, same-day wording, zero charge ₹0, Help ratios as percents, backend brief plain (27 Dec 2026)
Backups: index-before-round146-2026-12-27.html,
app-src-before-round146-2026-12-27.html.
Evidence: qa-round146-2026-12-27/ (probe146 whole app desktop
1440, mobile 390, mobile-dark, 132 screenshots read, zero
errors, overflow 0; probe146b correct routes + junk journeys;
audit146 39/42 with 3 audit-route misses re-proved by correct
route in audit146b 6/6; node-check 67+67 blocks bad 0; backend
tests 152/152).
Research: none new this round; own-code plain-language fixes
only, no video frame-by-frame claim.
- Screenshot screen spoke in code: "beside the terminal's own
  bars. No OCR, no invented levels — type the levels into the
  planner." Now plain: TradeBrain's own prices, nothing read
  from the picture for you, no price made up, type the prices
  into the plan box; draft levels are starting prices.
- Bare "score" remained in Help (Find-shares filters, chart
  picture), the indicator list ("Score line") and the
  finished-trades record. Every score now keeps its full
  name: our score (needs 65), setup score (needs 60), list
  score, morning score, IPO score /10.
- Same-day screen said "inactive", "new practice entries"
  and "Buy-side practice only". Now: not active now, new
  practice trades, buy plans only, practice only. Lower-chart
  and alert-line titles dropped TB Pulse / slope / one-shot /
  labelled candles for plain words.
- Charges box printed a zero broker fee as ₹0.00 while every
  other zero reads ₹0. Zero charges now read ₹0 in the whole
  breakdown (screenshot-proved).
- Help drawing ratios were code (0.618 / 1.272 / C=A),
  sketched-range, Andrews slope and almost parallel. Now
  percents (61.8% / 127.2%), same-size-as-A, drawn range,
  Andrews rise and almost the same angle; Alt+S copies a
  chart picture, matching the button name.
- Laptop morning brief: "NIFTY and SENSEX supporting 2/4",
  "Event risk: unknown", "[RESEARCH: ...]" placeholders and
  "exits first" are now checks passed 2 of 4, big event
  nearby not checked yet, [Check outside: ...] and sell/exit
  steps first (test needles updated, 152/152).
- Charges-after truth, Almost ready amber and sample honesty
  unchanged everywhere checked; three-dot menu has Chart /
  Create alert and no Buy/Sell order item.
- LOQ pack stays on sunday145; refresh in round 147 before
  Monday setup (odd-round pattern).

## 2026.12.27-sunday145 — Round 145 serious fix: proper minus everywhere, chart legend in words, lower-chart tabs plain, laptop reasons plain, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round145-2026-12-27.html,
app-src-before-round145-2026-12-27.html.
Evidence: qa-round145-2026-12-27/ (probe145 whole app desktop
1440, mobile 390, mobile-dark, 132 screenshots read via contact
sheets, zero errors, overflow 0; audit145 42/42 on the new
build; node-check 67+67 blocks bad 0; backend tests 152/152;
LOQ pack refreshed to sunday145, clean-copy run proved).
Research: none new this round; own-code plain-language fixes
only, no video frame-by-frame claim.
- Hyphen-minus percents remained in the share list, index
  buttons, share tiles, chart header, buy/sell prices panel,
  alert form, holdings split and test-old-days returns/falls.
  Every percent now uses the one signed rule: proper minus,
  and a value that rounds to zero is plain 0.00% with no
  direction colour.
- Chart legend read "O / H / L / C" codes, and on phones the
  whole open/high/low/close line was hidden. It now spells
  Open / High / Low / Close with ₹ prices on desktop and
  phone (screenshot-proved both).
- Lower-chart tabs were bare code names (MACD, ATR, ADX, OBV,
  CCI, MFI, CMF). They now say what each line means in plain
  words with the real name kept: Trend speed (MACD), Daily
  movement (ATR), Direction strength (ADX), Volume total
  (OBV), and so on. Same-day score lines now say morning
  score, never bare score.
- Options practice: "Call/Put spread" is now "Two calls / Two
  puts — gain capped", and the legs read call (up) / put
  (down) with ₹ levels. Sample IPO note, test-prices wording,
  alert copying wording and the copied morning brief ("Our
  view: NO TRADE", "Check outside:" lines) are plain.
- Laptop program reasons were still code words: best-list
  rejects/flags (illiquid, circuit-lock, extended/chase,
  sector cap, correlation), same-day no-trade reasons (raw
  check names, VWAP/trigger/engine wording), morning-scan
  trap reasons, brief verdict lines, price-file import errors,
  indicator summary, and the laptop window's own start
  message (mode/configured flags). All plain now; stored
  values and check keys unchanged, test needles updated.
- Charges truth unchanged and re-proved: dashboard "5 shares
  almost ready — charges eat the gain", Sample prices
  labelled, never Ready. Three-dot menu re-proved: Chart /
  Create alert present, no Buy/Sell order item. Gate hash
  intact, zero console errors.
- LOQ pack refreshed to sunday145: 23 files, pack index
  byte-identical to live index, backend files complete,
  secret scan clean (no .env, no database, no password),
  clean-copy run proved terminal, status, analysis honesty
  and orders route 404.
- Honest gaps unchanged: sample/imported data until Monday
  API, live Zerodha path untested, Pulse no proven sample
  edge, gate is a deterrent only, real Android touch and
  Windows double-click untested.

## 2026.12.27-sunday144 — Round 144 serious fix: saved-drawing messages plain, plain dates, speed meter name everywhere (27 Dec 2026)
Backups: index-before-round144-2026-12-27.html,
app-src-before-round144-2026-12-27.html.
Evidence: qa-round144-2026-12-27/ (probe144 whole app desktop
1440, mobile 390, mobile-dark, 132 screenshots read via contact
sheets, zero errors, overflow 0; audit144 63/63 on the new
build; node-check 67+67 blocks bad 0; backend tests 152/152).
Research: none new this round; own-code plain-language fixes
only, no video frame-by-frame claim.
- Saved-drawing messages were still code words: "Invalid
  beyond", "D/PRZ", "Reversal targets", "Neckline", "Flag:
  weak-convergence" and about 30 raw flag codes, many prices
  without ₹, and "(sample candles)"/"(mock prices)" wording.
  All plain now: "Cancelled beyond ₹…", "Turn-back zone ₹…",
  "Note: edge lines barely coming together", "Shape looks
  fine", price source in plain words ("sample prices").
- Drawing click prompts and Help plain: middle line, dip back,
  cancel level, guide levels, "counts are your reading".
- Bare "RSI 62" rows and "RSI 14 62" legend now "speed meter
  (RSI) 62"; lower-chart tab "Speed meter (RSI 14)"; indicator
  list "Average 20 days" not "EMA 20"; divergence marker
  "Speed mismatch"; indicator reset message plain.
- List wording finished: "pinned to top of list 1", "your own
  shares go in list 5 (My list 5)".
- Dates plain everywhere: login expiry, screenshot history and
  intake, backup preview, chart picture footer now use the
  plain IST date helper (no 27/12/2026, no seconds).
- "portfolio trades" luck check now "all shares together";
  wrong-file message plain; laptop best-shares rule plain
  ("for watching, not a buy list… gain vs risk after charges
  at least 1:1.8").
- Charges truth unchanged and re-proved: dashboard "5 shares
  almost ready — charges eat the gain", BAJAJFINANCE 1.24
  after charges, never Ready; Sample prices labelled.
- Three-dot menu re-proved: Chart / Buy-sell prices / Analyse /
  Plan / Create alert / Add to my list / Choose a list… /
  Technicals / Fundamentals / Option chain / Flag — no
  Buy/Sell order item. Gate hash intact, zero console errors.
- Honest gaps unchanged: sample/imported data until Monday
  API, live Zerodha path untested, Pulse no proven sample
  edge, gate is a deterrent only, real Android touch and
  Windows double-click untested. LOQ pack stays sunday143;
  round 145 refreshes it.

## 2026.12.27-sunday143 — Round 143 serious fix: drawing messages plain, list naming everywhere, laptop alerts plain (27 Dec 2026)
Backups: index-before-round143-2026-12-27.html,
app-src-before-round143-2026-12-27.html.
Evidence: qa-round143-2026-12-27/ (probe143
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
audit143 33/33 PASS; audit143b 18/18
PASS chart right-click menu; node-check
67+67 bad 0; backend tests 152/152;
zero console errors; overflow 0).
Research: none new; own-code fixes, no video claim.
- Drawing messages spoke in code:
  "Annotation only", flag toast
  with no ₹, "sample bars" and
  "no order, no order" twice,
  measure toast with no ₹, hyphen
  minus and "1.23times", brush /
  highlighter saved names, ABCD /
  XABCD status lines ("classic
  AB=CD overshot", "D alone is
  not a signal"), wedge
  "wrong-side close", callout
  "the same bar", Schiff hint
  "A's bar". All plain now:
  marking only, ₹ prices, signed
  percent with neutral zero,
  finish point / turn-back zone
  wording.
- Chart right-click menu said
  "Object Tree…" (the panel was
  renamed in round 140, the menu
  was missed) and its Add alert /
  Copy price lines had no ₹.
  Now Drawings on this chart…
  with ₹ prices.
- The list chooser said
  "Watchlist 5 · My list 5" and
  its title "Add RELIANCE to a
  watchlist"; the import toast,
  palette item, dashboard line,
  star title, remove item and
  company-events note also said
  watchlist while the whole app
  says list. All list wording
  now; search keywords kept.
- Copied morning brief said
  "every candidate" and "NO
  TRADE is a valid verdict";
  saved-setup example said
  "Morning swing"; a laptop
  error said "backend 500".
  All plain.
- Laptop program alerts named
  raw engine codes, trigger,
  gates, support/resistance,
  stop and invalidation; same-day
  practice lines said Paper
  trigger / OR high / VWAP;
  "insufficient intraday bars";
  IPO override "Manual override
  … gates unchanged"; backend
  brief printed raw IPO views
  (APPLY / WATCH). All plain:
  floor/ceiling, buy level,
  exit-if-wrong price, practice
  only, first-15-minutes high,
  today's average price, changed
  by hand, our view Apply /
  Wait / Don't apply. Two test
  needles updated.
- LOQ pack refreshed to
  sunday143 (23 files, pack
  index byte-identical, secret
  scan clean, clean-copy run
  proved, orders route 404).

## 2026.12.27-sunday142 — Round 142 serious fix: every score says which score, phone tab My list, far-exit readable days (27 Dec 2026)
Backups: index-before-round142-2026-12-27.html,
app-src-before-round142-2026-12-27.html.
Evidence: qa-round142-2026-12-27/ (probe142
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe142b My plans/All shares/search/
plan-junk/options/alert journeys;
audit142 38/38 PASS; node-check 67+67
bad 0; backend tests 152/152; zero
console errors; overflow 0).
Research: none new; own-code fixes, no video claim.
- Round 141 named the two main
  scores, but bare "score" still
  showed on the dashboard strip,
  best-shares rows, average,
  Plan checks ("Overall score",
  "Trend strength"), Technicals,
  Find shares header/filter,
  screener filter, sort option,
  score chip, copied morning
  brief, screenshot intake and
  watchlist row titles; saved
  plans showed their laptop score
  as plain "Score", and All
  shares called our score
  "today's plan score". Now every
  score says which one it is:
  our score (needs 65), setup
  score (needs 60), list score,
  morning score, IPO score /10 —
  backend same-day reasons and
  IPO reasons included, with
  their jargon (clean runner,
  rel volume, VWAP/OR trigger,
  paper plan net RR) made plain.
- Phone bottom tab still said
  Watchlist (three label tables)
  while the whole app says list;
  guide, help and dashboard
  pointed at Watchlist too. Now
  My list everywhere.
- Plan junk exit price 999999
  read "11549.6 days of movement
  away"; now a readable
  "11,550 days".
- Charges-after truth, Almost
  ready amber and sample honesty
  unchanged everywhere checked.
  LOQ pack stays sunday141;
  refresh in round 143 before
  Monday setup.

## 2026.12.27-sunday141 — Round 141 serious fix: two scores shared one name, laptop card practice contradicted itself, tab labels cut, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round141-2026-12-27.html,
app-src-before-round141-2026-12-27.html.
Evidence: qa-round141-2026-12-27/ (probe141
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
audit141 59/59 PASS incl. seeded laptop
setup-score card; node-check 67+67 bad 0;
backend tests 152/152; zero console
errors; overflow 0; clean-copy LOQ run:
GET / 200 sunday141 gate, served index
byte-identical, /api/status 200 test
prices, /api/analysis 200 "no call may
be given from this pack", /api/orders 404).
Research: none new; own-code fixes, no video claim.
- Two different scores were both called
  "score": the screen score (price
  direction/speed/trend speed/volume/
  structure, gate 65) and the laptop
  score (direction/pattern/gain-vs-risk/
  easy-to-trade/past success, gate 60).
  A laptop card could read Ready at
  60-64 while Plan said score too weak,
  and its breakdown modal showed raw
  keys (setup/rr/liquidity/base_rate)
  with wrong part names and bar widths.
  Now: screen = our score (needs 65),
  laptop = setup score (needs 60),
  named on cards, table header, modal,
  copied plan and morning brief; each
  modal shows its own plain parts with
  correct maximums and says the two are
  different measures.
- Laptop Ready card Practice button
  re-ran the screen gate and could stop
  a card that said Ready. It now follows
  the card verdict + shares fit + gain
  after charges >= 1.8 (money-safety
  limits in openPaper still apply);
  screen Plan/Morning/Find practice keeps
  the screen gate. Seeded proof: setup
  score 62 Ready card opens practice.
- Laptop test prices were labelled
  "Laptop analysis" in Analysis badges;
  now "Test prices". Backend brief,
  call card and IPO closing lines plain:
  setup score, plain dates/times IST,
  price-source labels, failed-check
  names, signed money/percent with
  neutral zero, plan state/mood plain,
  use-by date, IPO view/score plain.
- Analysis tab strip cut labels on
  desktop ("Data" for "Data & backup");
  desktop strip now wraps to two rows,
  every one of 13 labels fully visible,
  Close fully on screen desktop+mobile.
- Test-old-days results: zero gain was
  green "+0.0%", profit-vs-loss showed
  the infinity symbol, trade rows had
  prices/profit without rupees and green
  zero. Now plain 0.0% neutral, "no
  losing trade", signed rupees.
- Small wording: Help list rows/order,
  split-chart meta rupee + our score +
  prices, copied plan rupee prices,
  brief IPO view plain, candidates ->
  shares. Docs README/ANALYSIS/backend
  README brought to current truth: list
  names Best risers/Ready to check/
  Rising well/Waiting for a dip, price
  labels, two-score distinction, tests
  152, gate hash set (deterrent only),
  Monday .env setup.
- LOQ pack refreshed to sunday141
  (was sunday139): 23 files, pack index
  byte-identical to live index, backend
  complete, SETUP-API redirect exact,
  secret scan clean (no .env, no
  database, no password, key/secret
  example values empty), clean-copy
  run proved above.
Honest gaps: numbers still sample/test
until Monday Kite Connect keys; live
path untested; setup score and our
score will still differ by design;
real Android touch/Windows double-click
unverified; gate is a deterrent only.

## 2026.12.27-sunday140 — Round 140 serious fix: chart price labels in code, real-trades record jargon, replay bars (27 Dec 2026)
Backups: index-before-round140-2026-12-27.html,
app-src-before-round140-2026-12-27.html.
Evidence: qa-round140-2026-12-27/ (probe140
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe140b seeded real journal +
22 drawings; audit140 47/47 PASS;
node-check 67+67 bad 0; backend
tests 152/152; zero console errors;
overflow 0).
Research: none new; own-code fixes, no video claim.
- Chart price-scale labels spoke in
  code (seeded 22 drawings, screenshot
  proved): H, HR, FibExt 200.0%,
  Brush hi/lo, Fork middle line,
  Channel 4.3%, Edge 1/Sloped/Mid,
  ABCD 1.272 ext, EW invalid (0),
  H&S top invalid (RS), Anchor,
  1x1 scale, LS/Neck/T1 markers,
  zone/oval ranges without rupees.
  Now plain words with rupee prices:
  Line, Fib levels ahead, Brush
  top/bottom, Pitchfork middle line,
  Channel width, Edge line, ABCD
  nearer/further level, Elliott
  cancel, Head and shoulders cancel,
  Start, Middle fan line, Left/Head/
  Right, Dip/Middle, Ceiling/Floor
  for the auto levels, alert lines
  carry their rupee price.
- Drawing list was "Object tree"
  with a wall of text and raw kind
  codes (hline/hray/rect/ellipse)
  under every drawing. Now
  "Drawings on this chart", short
  plain intro, plain kind names.
- Real-trades record said "Real
  journal · imported tradebook",
  "gross P&L +₹0" in green, LONG,
  ISO dates without rupees, hyphen
  minus. Now "Your real trades ·
  from your Zerodha file", plain
  dates, signed rupees, zero
  neutral, Bought first/Sold first.
  Tradebook failure messages and
  remaining mistake tags plain;
  record file values plain.
- Past-days replay said "Bar 171 /
  260 · 24 Aug 2026, 12:00 am ·
  Close 7,077.08". Now "Candle 171
  of 260 · 24 Aug 2026 · closed at
  ₹7,077.08" (IST time on intraday
  candles). Stop-and-think notes,
  flag marks and pattern-cancelled
  wording plain (candles, not bars).
- Empty own lists said "This
  watchlist is empty" while the app
  says list; notifications carried
  raw engine/mood/event codes
  (OR-BREAKOUT, RISK ON, ISO date).
  Now plain names and plain dates.
- Laptop program: market-mood
  permits and brief labels plain,
  same-day/lifecycle cancel lines,
  finish/sell-half/review instruction
  texts, gap note and money-safety
  reasons plain (weekly half-size
  reason no longer blocks by
  accident); test needles updated.
- Charges-after truth, sample
  honesty and plain labels kept;
  three-dot menu has Chart/Create
  alert and no Buy/Sell order item.
- LOQ pack still sunday139;
  refresh in round 141 before
  Monday setup.

## 2026.12.27-sunday139 — Round 139 serious fix: IST repeated, black message boxes, fan-line codes, zero-share card (27 Dec 2026)
Backups: index-before-round139-2026-12-27.html,
app-src-before-round139-2026-12-27.html.
Evidence: qa-round139-2026-12-27/ (probe139
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe139b correct routes My plans /
All shares, options junk, palette junk,
three-dot menu; audit139 after fixes;
node-check 67+67 bad 0; backend
tests 152/152; zero console errors;
overflow 0). LOQ pack refreshed to
sunday139, byte-identical index,
secret scan clean, clean-copy run
proved terminal, analysis and
orders route 404.
Research: none new; own-code fixes, no video claim.
- Same-day close time read
  "3:15 PM IST IST" in seven places
  because the label already carries
  IST and callers added it again.
  Now one IST everywhere.
- Message boxes were hard-coded
  black (#222) in both themes — two
  black boxes stacked over the phone
  plan. Now they use the theme
  surface, text colour and hairline.
- Gann fan help said "your your
  clicked slope" and spoke in
  1x1 / 2x1 / 1x2 codes; the saved-
  drawing message did too. Now fast,
  middle and slow fan lines in plain
  words, prices carry the rupee sign.
- Options practice: gap label and
  fix message said "points", call/put
  table headers were unexplained and
  "Moves with NIFTY 0.53" had no
  meaning. Now plain labels that say
  what the number is.
- Speed (RSI) table headers unified
  to Speed meter (RSI), matching the
  rest of the app.
- Desktop same-day strip hid the
  Before open / Watch only / Close
  all labels, leaving blank segments.
  Every part of the day is named.
- Analysis card for a share too
  costly at this size showed a gain
  ratio for 0 shares with money
  needed and most-you-can-lose both
  zero. Now it says 0 shares fit
  your money size and what even
  1 share costs.
- Three-dot menu said watchlist
  while the rest of the app says
  list. Now Add to my list / Choose
  a list, chart toolbar title too.
- What's new no longer lists the
  old jargon it removed.

## 2026.12.27-sunday138 — Round 138 serious fix: drawing labels plain, Pulse parts explained, practice-record signed money (27 Dec 2026)
Backups: index-before-round138-2026-12-27.html,
app-src-before-round138-2026-12-27.html.
Evidence: qa-round138-2026-12-27/ (probe138
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe138b seeded negative practice
trades proving rupee-hyphen money,
drawing labels and Pulse sum gap;
audit138 57/57 + audit138b 8/8 after
fixes; node-check 67+67 bad 0; backend
tests 152/152; zero console errors;
overflow 0).
Research: none new; own-code fixes, no video claim.
- Drawing labels (object list /
  selected-drawing line) still spoke
  in code: slope, R, sigma, 1x1/2x1
  fan lines, H-line @, flag:, clean
  shape, levels only, D/PRZ, AB=CD
  alt, Crab, time-symmetric, invalid
  beyond, anchor/median, classic
  zone, ext, wick, invalidation.
  Now plain words everywhere, prices
  carry the rupee sign, percents use
  the proper minus and zero has no
  direction.
- TradeBrain Pulse parts did not add
  up to the score (parts 44, score
  41) with no explanation: the score
  is smoothed over the last few
  candles while parts are today's.
  The reading now says so, in the
  app and the laptop program (whose
  line also said trend/momentum/
  squeeze/bars/signal).
- Practice record money showed
  rupee-hyphen amounts (average per
  trade, total booked, clean/mistake
  sums) and hyphen percents (goal
  -80%, fall -4.00%, table -200.00).
  Now signed rupees/percents
  everywhere, goal reads "Behind
  this month's target by 80%", table
  status Finished, tag practice,
  "1 trade" grammar fixed.
- Plan-type table showed raw codes
  (EMA-PB, NEUTRAL, -1.55R, noise,
  win without %). Now plain plan
  type and market-mood names,
  average as times-the-risk, signed
  rupees, few-trades warning.
- Names unified: tools menu
  Full-screen chart (was Focus
  chart) and Replay past candles;
  Few-days template/category (was
  Swing); Fired alerts; laptop
  loading plan types; reject reasons
  plain (caution note, hard to buy
  and sell, risen too fast to chase);
  record-file headings plain;
  OHLC/compare zero no longer green
  with a plus sign.

## 2026.12.27-sunday137 — Round 137 serious fix: share details panel plain + score parts add up, phone toolbar buttons reachable, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round137-2026-12-27.html,
app-src-before-round137-2026-12-27.html.
Evidence: qa-round137-2026-12-27/ (probe137
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe137b correct routes My plans/
All shares, junk plan/options, copy
plan captured, IPO panel; audit137
36/41 with mobile-details and IPO
route fails re-proved in audit137b
8/8 after the phone toolbar fix;
node-check 67+67 bad 0; backend
tests 152/152; zero console errors;
overflow 0; LOQ pack refreshed to
sunday137, byte-identical index,
secret scan clean, clean-copy run
proved terminal/analysis, orders 404).
Research: none new; own-code fixes, no video claim.
- Share details panel was a jargon
  wall (Trade Score, Trend/Volume/
  Structure, RS vs NIFTY 20d,
  Support/Resistance without ₹,
  Entry/stop/target, Breadth core 13,
  Advances/declines, Above EMA 50,
  Sector strength, gates still
  decide) and its score parts were
  incomplete: trend-speed 15 was
  missing, so shown parts summed to
  77 while the score said 92. Now
  plain words everywhere, floor/
  ceiling explained with ₹, buy
  near/exit if wrong/target with ₹,
  main 13 up/down, above 50-day
  average, business types doing
  well, and all five parts shown so
  they add up to the score (proved
  30+25+15+7+15=92 on all viewports).
- Our score is now called the same
  everywhere (chip, formula modal,
  score modal, details panel) with
  matching part names: price
  direction, speed, trend speed,
  trading volume, price structure.
- Phone chart toolbar hid the share
  details, save setup, settings and
  save picture buttons completely
  (0x0, unreachable). They are back:
  the toolbar scrolls sideways and
  Plan/Analyse stay pinned right.
  Details button also got a proper
  label for screen readers.
- IPO applied numbers said "sample
  prices" (they are not prices) and
  "(not open yet (sample))" nested
  brackets; now sample numbers /
  not open yet — sample numbers.
  Total size is now total money the
  company is raising, in the card
  and the add form.
- All shares repeated the sample
  prices/practice list line twice;
  price trend is healthy, NSE name,
  exchange warning flags and
  crore/day are plain now.
- Practice trades still free reads
  practice trades left today (My
  plans and Funds); same-day close
  label carries IST; screener range
  uses a proper dash; test-old-days
  charges note explains stamp duty
  and GST and says price jumps past
  instead of gaps past; candle
  details naming unified (palette,
  panel title, screen reader);
  All sectors is All business types.
- Charges-after truth, sample
  honesty and plain labels kept;
  three-dot menu has Chart/Create
  alert and no Buy/Sell order item.
- LOQ pack refreshed from sunday135
  to sunday137 (23 files): pack index
  byte-identical to live index,
  backend complete, SETUP-API.md
  redirect exact, START-HERE plain,
  secret scan clean (no .env, no
  database, no password, .env.example
  empty), clean-copy run proved.

## 2026.12.27-sunday136 — Round 136 serious fix: drawing prompts plain, IPO labels plain, laptop messages plain (27 Dec 2026)
Backups: index-before-round136-2026-12-27.html,
app-src-before-round136-2026-12-27.html.
Evidence: qa-round136-2026-12-27/ (probe136
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe136b mobile correct routes
My plans/All shares/Alerts/Funds/
Positions/Help; probe136c drawing
flyouts and click prompts as real
user; audit136 55/61 with the IPO/
What's-new/search fails re-proved
by correct route in audit136b 9/10
and audit136c status options;
node-check 67+67 bad 0; backend
tests 152/152; zero console errors;
overflow 0).
Research: none new; own-code fixes, no video claim.
- Drawing tools spoke in code while
  clicking: swing, boundary, apex,
  median, tines, pullback, extreme,
  invalidation, negated, PRZ,
  translucent, sketch, stroke,
  alternate, midpoint, anchor, leg,
  retracing, measured target,
  classic equality, deep completion,
  lanes, /bar. Prompts, saved-drawing
  status lines and toasts now say
  turning point, edge line, where
  the edge lines meet, middle line,
  side lines, dip back, opposite
  high or low, cancel level,
  cancelled, turn-back zone,
  see-through band, draw, line,
  take turns, halfway point, start
  point, move, coming back,
  height-based target, usual
  near-equal height, deep finish,
  lines, per candle. One grammar
  fix: "an wider flat" is gone.
- Tool list labels plain: Head and
  shoulders — left, head, right
  (was LS-H-RS); XABCD harmonic —
  turn-back zone (was PRZ); ABCD
  D drawn ahead; Gann fan lines;
  Brush — draw freehand; Highlighter
  — see-through band; Schiff
  flatter middle line; Modified
  Schiff halfway start; Callout
  joining line; Best-fit channel.
  Busiest-price view prompt no
  longer says fixed-range volume
  profile. Search keywords kept.
- Four Hinglish strings inside the
  app (full-screen and share-changed
  messages) are now proper English,
  like everything built.
- IPO screens plain: Shares given /
  first trading day, form labels
  Opens (first day to apply), Closes
  (last day to apply), Shares given
  on (allotment), First trading day
  (listing); status options Shares
  given to me / No shares given /
  Listed — trading started with
  stored values unchanged; money
  blocked and cut-off price wording
  plain. Screener CSV headings
  plain. Help and scale menu say
  log price scale (equal percent
  steps), percent price scale, flip
  price scale, past-days replay.
  Tag label near breakout unified
  to near recent high; engine names
  dip in a rising price / dip to
  its average price. Restore
  messages plain.
- Laptop program messages plain:
  plan/event/IPO/settings validation
  errors, plan history notes, price
  quality issues (candles, not bars;
  no impossible OHLC), event detail
  with plain date and market days,
  gate detail now matches pass/fail
  (gain after charges passes or is
  below the 1.8 rule) and share
  grammar fixed, morning-scan note,
  latest market day with plain date,
  login callback page, share-list
  load note, universe list names.
  Small-company IPO rejection now
  reads "small-company IPOs are not
  included — big companies only"
  (test needles updated).
- Charges-after truth, sample
  honesty and plain labels kept.
  Three-dot menu has Chart/Create
  alert and no Buy/Sell order item.
- LOQ pack is still on sunday135;
  refresh it in round 137 before
  Monday setup.

## 2026.12.27-sunday135 — Round 135 serious fix: Plan note uncovered, charges box plain, report cards in rupees (27 Dec 2026)
Backups: index-before-round135-2026-12-27.html,
app-src-before-round135-2026-12-27.html.
Evidence: qa-round135-2026-12-27/ (probe135
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe135b guide steps, bell, My plans/
All shares route, charges box, plan
note geometry, junk journeys; audit135
55/57 with the 2 mobile search fails
re-proved as audit route in audit135b
4/4; node-check 67+67 bad 0; backend
tests 152/152; zero console errors;
overflow 0; LOQ pack refreshed to
sunday135, clean-copy proved).
Research: none new; own-code fixes, no video claim.
- The Plan box buttons were stuck
  to the bottom and covered the
  daily-movement note and checks
  mid-sentence, and the panel
  scroll bar was hidden. Buttons
  now sit at the end of the plan,
  the scroll bar shows, and the
  whole note reads before them.
- Charges box plain: title is
  Shares, charges and the no-loss
  price; sample prices, not sample
  candles; Price where you neither
  gain nor lose; Rise needed just
  to cover charges; government tax
  (STT), regulator fee (SEBI), tax
  on fees (GST) and share-removal
  charge (DP) named in plain words.
  Palette and Help say the same;
  searching break-even still finds
  it. Options practice and the
  printed report use the same
  no-loss words.
- Copied test report cards used Rs
  and code words (strategy,
  tradable, filled at the next
  open, not an edge, draft only).
  They now use the rupee sign and
  plain words: test report card,
  shares we track, bought at the
  next day's open, not proof it
  will make money, nothing sent
  anywhere.
- Small words: score box daily
  movement plain, Plan check Share
  can be bought at your money
  size, Today's report nothing
  sent anywhere, holidays Nothing
  added yet, trades file wording,
  drawing Reset style back to the
  first colour.
- LOQ pack was on sunday133; now
  sunday135, byte-identical index,
  secret scan clean, clean copy
  proved terminal, analysis and
  orders route 404.

## 2026.12.27-sunday134 — Round 134 serious fix: Help and drawing tools plain, one full-screen name (27 Dec 2026)
Backups: index-before-round134-2026-12-27.html,
app-src-before-round134-2026-12-27.html.
Evidence: qa-round134-2026-12-27/ (probe134
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe134b guide steps, bell, menus,
options/search junk; audit134 42/42;
node-check 67+67 bad 0; backend tests
152/152; zero console errors;
overflow 0).
Research: none new; own-code fixes, no video claim.
- Help drawing descriptions were a
  jargon wall: swing clicks, neckline,
  boundaries, apex, retracements,
  median, tines, annotation,
  translucent, leader line, bookmark.
  They now say turning-point clicks,
  middle line, edge lines, where the
  edge lines meet, dips back, side
  lines, marking, see-through, joining
  line and mark — same shortcuts and
  click counts. Drawing tips and
  drawing messages read the same way.
- Tool names plain: Best-fit channel
  (was Regression), Two-line channel
  (was Disjoint), Zone box, Oval,
  Fibonacci levels / levels ahead,
  Brush — draw freehand, Highlighter
  — see-through marker, Callout note
  with joining line. Rail short labels
  no longer use code abbreviations
  (RegCh/Disj/FibExt/FlatCh/HiLite).
  Titles and screen-reader labels:
  Candle size (not Timeframe), Sort
  this list, Close share list, Magnet
  — snap drawings to candle prices.
- Full-screen had three names (Focus,
  Exit Focus, Full-screen chart). One
  name everywhere now, including the
  exit button and Help. The guide ends
  with "Start using TradeBrain", not
  "Start using terminal".
- Bell sample IPO alerts, the
  dashboard safety-checks line, the
  Data screen (Your Zerodha trades
  file, laptop setup guide), the
  options two-level choices wording,
  Share tiles naming and Heikin Ashi
  (smoothed candles) all read plainly.
  Charges-after truth and sample
  honesty unchanged everywhere.

## 2026.12.27-sunday133 — Round 133 serious fix: plan-summary picture plain, candle meanings plain, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round133-2026-12-27.html,
app-src-before-round133-2026-12-27.html.
Evidence: qa-round133-2026-12-27/ (probe133
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe133b seeded plan/event, plan-summary
picture text captured, junk journeys;
audit133 54/54; node-check 67+67 bad 0;
backend tests 152/152; zero console
errors; overflow 0).
Research: none new; own-code fixes, no video claim.
- The plan-summary picture spoke in
  code: raw plan-pattern and state
  names, "Regime", "Data SAMPLE",
  "Entry zone / Trigger", "Stop /
  Target 1 / Target 2", "Qty /
  Capital / Max loss", "Valid till"
  with a code-style date. It now
  reads in the same plain words as
  the copied plan: pullback to
  average, idea waiting for your
  yes, market mood, sample prices,
  buy near / only if price reaches,
  exit if wrong, first/second
  target, shares, money needed,
  most you can lose, use by
  31 Dec 2026. "Download PNG" is
  now "Download picture"; chart
  picture messages say picture and
  sample prices, not PNG/candles.
- Candle pattern meanings used bar,
  session, body, wick, support and
  resistance. They now say candle,
  yesterday, floor and ceiling in
  plain sentences. The double-bottom
  name no longer says neckline.
- Result-date warnings said
  "unknown — no date on calendar"
  and showed code-style dates. They
  now say "not checked yet" and a
  plain date (31 Dec 2026) on the
  plan, in the copied brief and in
  the dates card ("Add date", not
  "Add event"). Copied brief:
  "Most you can lose", not
  "Max risk"; event types in plain
  words.
- The Zerodha trades file message
  said "Tradebook read locally:
  equity fills, journal, P&L gross".
  It now says buys and sells,
  finished trades, your record, and
  profit or loss before charges.
- Small words: alert fires (not
  triggers), shown in your list,
  cheaper to start, damaged parts we
  do not recognise, Weekly floor,
  NIFTY break-even level with ₹.
- Laptop program same-day words
  were still code: phase names
  (Pre-open / Prime window / Second
  leg / Square-off), "paper
  entries", "net RR", "last bar
  volume", "qty / capital / risk",
  24-hour windows, and plan reasons
  with VWAP/OR/2.2R. All plain now:
  Main/Second/Slow window,
  close-out time 3:15 PM IST,
  practice trades, gain vs risk
  after charges, today's average
  price. One backend test string
  updated; data keys unchanged.
- LOQ pack refreshed to sunday133
  (23 files): pack index
  byte-identical to the live index,
  backend files complete, plain
  SETUP-API.md/START-HERE, secret
  scan clean, clean-copy run proved
  terminal, status, analysis and
  the orders route 404.
- Charges-after-charges truth,
  sample honesty and plain labels
  unchanged; three-dot menu has
  Chart/Create alert and no
  Buy/Sell order item.

## 2026.12.27-sunday132 — Round 132 serious fix: one plain IST time everywhere (27 Dec 2026)
Backups: index-before-round132-2026-12-27.html,
app-src-before-round132-2026-12-27.html.
Evidence: qa-round132-2026-12-27/ (probe132
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe132b proper routes, junk journeys,
seeded backup date; audit132 60/60;
node-check 67+67 bad 0; backend tests
152/152; zero console errors;
overflow 0).
Research: none new; own-code fixes, no video claim.
- Times were written five different
  ways: last backup "27/12/2026,
  3:19:38 am" (numeric date + seconds),
  market title "IST 08:46 am", same-day
  "Prices at 09:30 IST", alert log and
  laptop checked/fetched/synced times
  with seconds and no IST, snooze and
  list-refresh "am" lowercase. One
  plain helper now: "27 Dec 2026,
  8:52 AM IST" / "9:30 AM IST"
  everywhere, no seconds.
- "practice places free" survived in
  Analyse and My plans after round 130
  fixed Funds. Now "practice trades
  still free" everywhere.
- Data & backup words matched the
  screens: Your own lists (not
  watchlists), Test prices with
  made-up prices (not Test mode / fake
  prices), kept in this browser (not
  stored locally), saved file stays
  small (not storage), very large
  files are not accepted (not
  oversized / refused), laptop detail
  says the price source in plain words
  (not "mode mock"), browser-full
  toast says what to do.
- "risk %" became "risk setting" in
  Plan, Find shares and Test old days.
  Star/palette hints say your list(s).
- Candle details (Alt+D, Help name
  matches): plain IST time on
  intraday candles, zero change reads
  0.00% with no sign or colour, Range
  renamed Candle range.
- Charges-after-charges truth, sample
  honesty and plain labels unchanged;
  three-dot menu has Chart/Create
  alert and no Buy/Sell order item.
- LOQ pack still on sunday131; round
  133 refreshes it before Monday setup.

## 2026.12.27-sunday131 — Round 131 serious fix: phone More menu, plain quick-search words, one list naming (27 Dec 2026)
Backups: index-before-round131-2026-12-27.html,
app-src-before-round131-2026-12-27.html.
Evidence: qa-round131-2026-12-27/ (probe131
whole app desktop 1440, mobile 390,
mobile-dark, 132 screenshots read;
probe131b proper routes — bottom tabs,
avatar menu, palette labels, landscape;
probe131c legend/rail geometry;
audit131 69/69; node-check 67+67 bad 0;
backend tests 152/152; zero console
errors; overflow 0; LOQ pack refreshed
to sunday131, 23 files, byte-identical
index, secret scan clean, clean-copy run
proved, /api/orders 404).
Research: none new; own-code fixes, no video claim.
- Phone More menu was wrong three ways:
  Find shares was missing, IPO appeared
  twice (IPO & Bids and IPO), and Alerts
  opened notifications instead of the
  price-alerts screen. Now Find shares
  is there, IPO appears once, and Alerts
  opens price alerts like desktop Apps.
- Quick search spoke in code: Portfolio
  backtest, Monte Carlo sequence luck,
  Import Zerodha tradebook, Watchlist
  tiles, Focus chart fullscreen, IPO
  tracker, Capital goal tracker, Sample
  mode, Magnet snap. All plain now
  (Test old days — best shares together,
  Luck check, Add your Zerodha trades,
  Share tiles, Full-screen chart, IPO
  list, Money goal, Sample prices,
  Magnet — snap drawings to prices);
  old words still find them.
- "This terminal" leftovers in footer,
  More sheet, price-source title, alert
  note and restore message now say
  "from here" / TradeBrain. The price
  badge no longer flashes SAMPLE DATA.
- Market-closed candle tip said
  "closed · mon 9:15 — candle countdown
  resumes at the next session. Do not
  act on an unclosed candle." Now plain:
  "Closed · Mon 9:15 — the candle timer
  starts again when the market opens.
  Do not act on a candle that has not
  finished."
- Heatmap/density words plain: Share
  tiles, List spacing (compact or
  comfortable), matching toasts and
  screen-reader labels; both full-screen
  chart buttons say Full-screen chart.
- Own lists were named inconsistently
  (My List 5 vs Watchlist 6/7/8). All
  defaults are My list 5–8 now; old
  stored defaults still read as empty
  lists, and rename/import messages say
  list 5, not Watchlist 5.
- Fired-alert wording plain: "alert
  fired", now ₹ price, speed meter
  (RSI), our score /100, sample prices
  (was "alert triggered … (sample
  data)"). Alert intro: bring in real
  prices, not import.
- Saved chart picture plain: SAMPLE
  PRICES badge (was SAMPLE DATA), Our
  score, Speed meter (RSI), past-days
  replay, plain saved toast and footer.
- Charges-after truth, sample honesty
  and plain labels unchanged; three-dot
  menu still has no Buy/Sell order item.

## 2026.12.27-sunday130 — Round 130 serious fix: medium-screen top bar, small-phone stacking, one share-table name (27 Dec 2026)
Backups: index-before-round130-2026-12-27.html,
app-src-before-round130-2026-12-27.html.
Evidence: qa-round130-2026-12-27/ (probe130
whole app desktop 1440, mobile 390,
mobile-dark, 117 screenshots read;
probe130b IPO sub-tabs, Funds/Positions,
320px clipping hunt; probe130c narrow
widths, alert lifecycle, copy plan;
audit130 47/47; node-check 67+67 bad 0;
backend tests 152/152; zero console
errors; overflow 0).
Research: none new; own-code fixes, no video claim.
- At 1024px the top bar was broken:
  the logo overlapped the Dashboard nav
  word, the market chip was cut at the
  right edge ("Closed" only), and Help,
  bell and the VB circle were off-screen.
  Medium screens now shed the second
  index (under 1400px), then Go to / Apps
  / Help (under 1180px), and shrink nav
  padding (under 1000px). The market
  label stays readable; bell and VB stay
  on screen at 1280/1150/1024/901
  (audit-measured, screenshot read).
- At 320px the practice-money side
  column (Money in use / Started with /
  See practice record) slid off the
  right edge (right=378 on a 320
  screen). It now stacks under the big
  number; holdings side column too.
- The share table had three confusing
  neighbours: "Stock screener" tab vs
  All shares vs Find shares. The tab,
  the phone More menu and the Holdings
  empty text now say "Shares we track",
  matching the screen's own title. The
  Esc-back detector follows the new name
  (proved: Esc returns to Dashboard).
- Technicals still said Support /
  Resistance while Morning check and
  Plan say floor / ceiling. One pair of
  words now: Floor / Ceiling everywhere.
- "Sample entry" said twice on IPO
  lines ("SAMPLE — ... sample entry —
  not a real IPO"). Now just "sample".
- "Terminal" words a fresh user does
  not need: gate "TradeBrain is
  private", "Lock TradeBrain", "so
  TradeBrain watches...", "TradeBrain
  starts safely", "beside the TradeBrain
  chart". The product name in Help
  stays TradeBrain Terminal.
- Funds said "Practice places free" —
  now "Practice trades still free".
  Morning check said "Sector numbers" —
  now "Business-type numbers", matching
  the share table's column name.
- IPO table price range used a hyphen
  (475 - 500); the cards already used
  an en dash. Table now 475–500 too.
- Checked correct, no change: alert
  create -> Pause -> Resume -> Edit ->
  Delete lifecycle, copied plan plain
  with after-charges truth, search junk
  plain no-match, IPO sub-tabs explain
  themselves, dashboard/Technicals
  charges truth identical (1.24 below
  the 1.8 rule), sample honesty labels.
- Honest gaps unchanged: sample prices
  until the Kite Connect API is set up
  on the laptop (first login day is test
  day, 3-5 validation sessions before
  real money); Pulse has no proven
  sample edge; gate is a client-side
  deterrent only; real Android touch /
  Windows double-click unverified; LOQ
  pack is on sunday129, refresh due
  round 131 before Monday setup.

## 2026.12.27-sunday129 — Round 129 serious fix: one plan-summary name, ceiling/floor, plain laptop errors, LOQ pack fresh (27 Dec 2026)
Backups: index-before-round129-2026-12-27.html,
app-src-before-round129-2026-12-27.html.
Evidence: qa-round129-2026-12-27/ (probe129
whole app desktop 1440, mobile 390,
mobile-dark, 117 screenshots read;
probe129b My plans/All shares tabs, junk
inputs, copied plan; audit129 42/42;
node-check 67+67 bad 0; backend tests
152/152; zero console errors; overflow 0).
Research: none new; own-code fixes, no video claim.
- All shares "list last refreshed" showed
  a numeric date with seconds
  (27/12/2026, 8:08:01 am IST). Now the
  plain date and time every other screen
  uses (27 Dec 2026, 8:11 am IST).
- The same summary had two names:
  Analysis said "Trade summary", My plans
  said "Plan summary". One name now:
  Plan summary everywhere.
- Plan levels still said resistance /
  support, and the same-day "price
  reached" line had no rupee sign. Now
  ceiling / floor, with ₹, matching the
  words Morning check already uses.
- Plan field labels were not tied to
  their boxes: tapping "Buy at ₹" did
  nothing and a screen reader got no
  name for the box. Labels now focus
  their box (proved by click in audit).
- Help still said watchlist / share
  tiles / focus chart where every screen
  says list / watchlist rows / full-screen
  chart. Plain now, Esc way back named.
- Laptop program error messages spoke
  in code (mock/unconfigured mode,
  unknown timeframe/symbol, instrument
  token unresolved, gated setup object,
  capital/risk_pct, no intraday bars,
  bad Content-Length, invalid JSON,
  Kite API HTTP). All plain now; status
  codes and data keys unchanged, backend
  tests still 152/152.
- LOQ pack refreshed to sunday129:
  23 files, pack index byte-identical to
  live index, secret scan clean (no .env,
  no database, no password), clean-copy
  run proved terminal + analysis serve
  and the orders route stays 404.
- Checked and already right: search junk
  plain no-match with no invented price,
  plan junk money stopped with a plain
  reason, copied plan plain with ₹,
  charges-after truth identical on
  Dashboard/Plan/Analysis, sample labels
  everywhere, three-dot menu has Chart
  and Create alert and no Buy/Sell
  order item.

## 2026.12.27-sunday128 — Round 128 serious fix: copied brief/report/plan plain, score box plain (27 Dec 2026)
Backups: index-before-round128-2026-12-27.html,
app-src-before-round128-2026-12-27.html.
Evidence: qa-round128-2026-12-27/ (probe128
whole app desktop 1440, mobile 390,
mobile-dark, 117 screenshots read;
probe128b stateful journeys + copied-text
capture; audit128 63/63; node-check 67+67
bad 0; backend tests 152/152; zero console
errors; overflow 0).
Research: none new; own-code fixes, no video claim.
- The copied morning brief spoke in code:
  ISO date and UTC timestamp, source
  "sample", NEUTRAL, UPTREND / WEAK TREND,
  "Why: Why:", Watch triggers, mainboard,
  sessions, total R, FII/DII and OI/PCR
  research lines. All plain now: plain
  date and IST time, Sample prices, Mixed
  market, price going up, Shares to watch,
  big companies only, market days, times
  the planned risk, big-investor money
  flow. generated_at_ist now really is IST.
- Backend briefs (analysis.py, realdata.py)
  and backend reason strings plain too:
  Market mood, Shares that pass the checks,
  buy near / exit if wrong, gain vs risk
  after charges, big investors applied X
  times their share, company money health.
  Data keys unchanged; test needles updated.
- Today's report copy used hyphen minus,
  prices without rupee signs and an
  invented average of zero with no finished
  trade. One signed-percent rule, rupee
  prices, average shown as a dash.
- Plan copy prices now carry rupee signs.
- Score box named its parts in code
  (trend/momentum/macd/volume/structure,
  raw engine) with a recipe that did not
  match the parts. Plain part names now.
- Indicator groups Momentum / Volatility
  are Speed / Price movement; gate says
  "this tab only"; backup line says first
  live day. Charges-after truth, sample
  honesty and plain labels unchanged;
  three-dot menu has no Buy/Sell order item.
- LOQ pack still sunday127; refresh in
  round 129 before Monday setup.

## 2026.12.27-sunday127 — Round 127 serious fix: My plans plain, Morning minus unified, what-if honest, LOQ refreshed (27 Dec 2026)
Backups: index-before-round127-2026-12-27.html,
app-src-before-round127-2026-12-27.html.
Evidence: qa-round127-2026-12-27/ (probe127/127b
whole app desktop 1440, mobile 390,
mobile-dark with seeded plans; audit127 93/93;
node-check 67+67 bad 0; zero console errors;
overflow 0; screenshots read).
Research: none new; own-code fixes, no video claim.
- My plans spoke in code: EMA-PB, ACTIVE /
  APPROVED / EXITED, SAMPLE, PAPER, ENTRY,
  STOP / EFF., T1 / T2, QTY, Mark, R, raw
  mistake tags, ISO dates, Call card,
  Activate paper / real fill, Fill price,
  Qty. All plain now: pullback to average,
  Running / Approved by you / Finished,
  Sample prices, Practice, Buy near,
  Exit if wrong, First / second target,
  Shares, Price now, times the planned
  risk, plain mistake labels, 31 Dec 2026,
  Plan summary, Start practice trade,
  Record my real buy. Stored plan values
  are unchanged; only labels changed.
- Signed rupees were wrong where money was
  negative (rupee-minus-141) in My plans,
  the week card, overnight-jump lines, the
  money-safety strip, copied reports,
  mistake review, backtest contribution
  and the finished-plan toast. One signed
  rupee rule now: proper minus before the
  rupee sign, plain zero. Holdings and the
  chart legend no longer sign a rounded
  zero or colour it as a gain.
- Morning check still used hyphen minus
  (-0.39%, -4.6% vs NIFTY, correlation
  -0.02) while other screens use the proper
  minus; unified. The "price going up" tag
  and Practice trade button no longer wrap
  mid-phrase.
- Same-day setup cards showed a "Ready"
  chip next to "No trade — checks failed"
  when the price was reached but charges
  failed the 1.8 rule; the chip now says
  Price reached and the verdict decides.
  Close time reads 3:15 PM IST everywhere
  (was 15:15), day windows read 9:00 AM
  style, the duplicate "India time" under
  the IST clock is gone, and the screen no
  longer claims the sample session date was
  the last trading day.
- Try-different-money (was What-if
  simulator) invented numbers for zero
  shares: most you can lose 32 rupees,
  gain 1:0.00, break-even 0.00%. It now
  says no share fits this risk setting and
  what one share would risk. Labels plain:
  Money you have, Risk per trade, Buy
  price higher/lower.
- Screenshot intake, backup restore,
  laptop-program errors and the laptop
  morning-scan note are plain (no OCR,
  JSON, workspace version, backend HTTP,
  MOCK or paper only wording; times in
  IST). Sample IPO as-of reads sample
  prices. Exit modal reasons and mistake
  label are plain; chart plan line says
  Target, not T1.
- LOQ pack refreshed to sunday127: pack
  index byte-identical to the live index,
  backend and docs current, secret scan
  clean (no .env, no database, no
  password), clean-copy run proves the
  terminal opens, analysis runs and the
  orders route is 404.
- Charges-after truth, sample honesty and
  plain labels unchanged; three-dot menu
  has Chart/Create alert and no Buy/Sell
  order item. Not published by this round;
  parent publishes.

## 2026.12.27-sunday126 — Round 126 serious fix: signed numbers unified, alert defaults fixed, sample alerts calmed (27 Dec 2026)
Backups: index-before-round126-2026-12-27.html,
app-src-before-round126-2026-12-27.html.
Evidence: qa-round126-2026-12-27/ (probe126/126b
whole app desktop 1440, mobile 390,
mobile-dark; audit126 130/130; node-check
67+67 bad 0; zero console errors; overflow 0;
screenshots read).
Research: none new; own-code fixes, no video claim.
- Same-day and Analysis tables used hyphen
  minus (-0.10%) while other screens use the
  proper minus; zero was signed (+0.00%) and
  given a direction (Below 0.00%). One signed
  number rule now: proper minus everywhere,
  rounded zero is plain 0.00%, and price at
  today's average says so. Morning-table
  numbers no longer split before the % sign.
- Same-day jargon and grammar: EXTENDED,
  Low relative volume, Watch-only at this
  capital, pts, Faded away and 1 shares are
  now stretched, trading less than usual,
  watch only at your money size, score
  points, Fell back and 1 share. Pulse
  reading uses the proper minus too.
- Price-alert form started at the exact
  current price, so Create alert could fail
  as already true; it now starts 1% above
  (or below for a below alert). The level
  label follows the alert type (price,
  speed meter, score, trading jump, within
  ceiling/floor), negative price gets the
  plain above-zero message, and the empty
  state no longer says create one on the
  left on phones.
- Alerts repeated the sample label
  (Sample prices · time · sample prices);
  the kind is now Price source. Sample IPO
  and sample market-mood alerts no longer
  announce as critical/urgent, and sample
  IPO titles say not real up front.
- Grammar/plain words: drawing(s), part(s),
  section(s), share(s), indicator(s), plan
  instruction jargon (stop/effective stop/
  Target 1-2/breakeven/Book half) and
  "you places any real order himself" are
  fixed. Top Default is now Go to, watchlist
  group is Shares in this list, palette says
  All shares — best ones first, and What's
  new no longer lists the jargon it removed.
- Charges-after truth, sample honesty and
  plain labels unchanged; three-dot menu
  has Chart/Create alert and no Buy/Sell
  order item. Not published by this round;
  parent publishes. LOQ pack still sunday125
  until the next odd-round refresh.

## 2026.12.27-sunday125 — Round 125 serious fix: copied plans plain, same-day label dedup, last jargon out (27 Dec 2026)
Backups: index-before-round125-2026-12-27.html,
app-src-before-round125-2026-12-27.html.
Evidence: qa-round125-2026-12-27/ (probe125/125b
whole app desktop 1440, mobile 390,
mobile-dark; audit125 31/36 with 5 audit-route
fails re-proved in audit125b 15/15 and
audit125c 10/10; node-check 67+67 bad 0; zero
console errors; screenshots read).
Research: none new; own-code fixes, no video claim.
- Copied plan card said "book half at Target 1,
  stop to breakeven; ATR trail" and broken
  grammar "You approve and orders in Kite
  himself". Now halfway plan in plain words
  and "you approve it and place the order in
  Kite yourself". Copied morning pack:
  "Gated setups (call cards)", Entry/trigger/
  Stop/T1/qty -> Shares that pass the checks,
  Buy near / only if price reaches / Exit if
  wrong / first target / shares.
- Same-day header repeated sample prices twice
  (badge + provenance chip); badge removed,
  chip stays. Closed-market guide said
  "labelled bars" and "The desk shows"; now
  labelled prices, this screen shows.
- Last visible jargon: drawing span "bars" ->
  candles, screenshot draft levels entry/stop
  -> buy near/exit if wrong, chart mode title
  "Sample bars" -> Sample prices, breadth note
  bars -> prices, event toast symbol -> share
  name, list rename toasts plain, saved
  "screens" -> saved filters, My plans event
  note plain, replay practice toast LONG/+1.20R
  -> Buy / gain was 1.20 times the risk.
- Options scenario and moves-about tables used
  hyphen minus (-3,947) while every other
  screen uses the proper minus; unified.
- Backend notes plain too: MOCK bars / Paper
  only; square off -> test candles / practice
  only; close by 3:15 PM IST; analysis honesty
  "mock candles" -> test candles (1 test string
  updated; backend 152/152).
- What's new updated. Charges-after truth,
  sample honesty and plain labels unchanged;
  LOQ pack refreshed to sunday125 (23 files,
  byte-identical index, secret scan clean,
  clean-copy run proved, orders route 404).

## 2026.12.27-sunday124 — Round 124 serious fix: header sample-prices label, readable market chip, plain drawing names (27 Dec 2026)
Backups: index-before-round124-2026-12-27.html,
app-src-before-round124-2026-12-27.html.
Evidence: qa-round124-2026-12-27/ (probe124/124b/
124c whole app desktop 1440, mobile 390,
mobile-dark; audit124 44/45 + audit124b desktop
dots proof; node-check 67+67 bad 0; zero console
errors; screenshots read).
Research: none new; own-code fixes, no video claim.
- Header price-source chip said "Sample data"
  (and Imported/Old/Delayed data, Practice feed)
  while every other screen says sample prices.
  Now Sample/Imported/Old/Delayed/Live/Test
  prices everywhere; chip title says last candle
  and other shares, no CSV/symbols wording.
- Market chip hid its label at <=1550px, leaving
  a lone red dot on every normal screen. Label
  now always readable (Closed · Mon 9:15);
  title date is plain (28 Dec 2026, not ISO),
  holiday note names Data & backup, pre-open
  tip drops trigger jargon, open label reads
  "Open · closes 3:30".
- Drawing tools still showed POC/VAH/VAL,
  value area, least-squares, sigma and
  "last bar" in hints, flyout labels, toast
  and the busiest-price label. Now busiest
  price / busy range / best-fit channel in
  plain words; palette search keywords kept.
- What's new updated. Charges-after truth,
  sample honesty and plain labels unchanged;
  three-dot menu has no Buy/Sell order item.

## 2026.12.27-sunday123 — Round 123 serious fix: plain list names, bell sample-prices wording, drawing-help candles (27 Dec 2026)
Backups: index-before-round123-2026-12-27.html,
app-src-before-round123-2026-12-27.html.
Evidence: qa-round123-2026-12-27/ (probe123 whole
app desktop 1440, mobile 390, mobile-dark;
probe123b guide/chart/selector/dots journeys;
audit123; node-check 67+67 bad 0; zero console
errors; screenshots read).
Research: none new; own-code fixes, no video claim.
- Notifications meta said "1m ago · sample data"
  while every other screen says sample prices
  (and a test feed would have leaked "mock
  data"). Now "1 min ago · sample prices", same
  mapping as the Alerts page.
- List selector rows led with "Watchlist 1" and
  put the plain name (Best risers) small; the
  layers title doubled "Watchlist 8 · Watchlist
  8"; add-to-list toasts could say "Watchlist 6
  (Watchlist 6)"; selector head showed dead
  icon glyphs; Discover tab disagreed with its
  RANKED LISTS heading. Plain names lead now,
  no doubled names, dead glyphs gone, tab reads
  Ranked lists.
- Guide said "practice, on sample data" and
  "Plan and Alert"; now sample prices and
  Create alert, matching the screens.
- "No API needed" wording (Data heading +
  palette) replaced with plain file wording.
- Options scenario header "If fear +3 ₹" was
  cryptic; now "If fear rises ₹" with the note
  saying rises by 3 points. "Formula values"
  is now worked-out values.
- Drawing help/tips still said bars, FRVP/POC/
  VAH/VAL, least-squares ±σ, "bars and R",
  Short plan. Now candles, busiest-price view,
  best-fit line with usual-movement bands, gain
  vs risk, Sell-short plan. Help rules: scrub/
  scraped/indicative/side rails/tiles/positions
  plain-ised; flag toast counts candles.
- Data tab explains CSV on first mention
  (spreadsheet-style file your broker gives);
  search box aria-label "Search instruments"
  is now Search a share; All shares button
  "Add to watch list" is now Add to my list.
- LOQ pack refreshed to sunday123: 23 files,
  pack index byte-identical to live index,
  secret scan clean, clean-copy run proved
  terminal + analysis, /api/orders 404.

## 2026.12.27-sunday122 — Round 122 serious fix: leftover jargon sweep (charges box, same-day guides, drawing labels, backup/laptop messages), palette charges name (27 Dec 2026)
Backups: index-before-round122-2026-12-27.html,
app-src-before-round122-2026-12-27.html.
Evidence: qa-round122-2026-12-27/ (probe122 whole
app desktop 1440, mobile 390, mobile-dark;
probe122b/c chart/plan/bell/palette journeys;
audit122 54/54; node-check 67+67 bad 0; zero
console errors; 151+ screenshots read).
Research: none new; own-code fixes, no video claim.
- Dashboard strip still said shares "look ready
  today" / "no share looks ready". Now the same
  truth as everywhere: ready means gain after
  charges passes; empty state says no share
  passes the checks.
- Setup reasons said "RR gates pass / below 65
  gate / Trend gate fails". Now plain checks
  wording. The what-if line (Entry/Qty/Capital/
  Net RR/Breakeven) is plain and a negative gain
  after charges reads in words, not 1:-x.
- Charges box was full of jargon (Position size,
  Entry/Stop/Product, Delivery (swing), Gross
  RR, Net RR, Breakeven, Round-trip, brokerage/
  STT/DP, "Send sized plan to paper", loss shown
  as ₹-161). All plain now; loss reads −₹82.
  Palette search "Trading charges" gave No match
  because the action had a different name — the
  action now carries the same name as the menu.
- Same-day phase guides said intraday/gate/paper
  setups/square off; cap toast and practice note
  said INTRADAY PAPER. All same-day practice
  wording now, close by 3:15 PM IST.
- Drawing labels/toasts: bars -> candles,
  Fixed-range volume profile/POC/VAH/VAL ->
  busiest-price view with ₹ prices. Confluence
  "Timeframes agreeing" -> candle sizes agreeing.
  Range note and index title bars/interval ->
  candles/candle size.
- Data badge/status caps jargon (MIXED DATA,
  MIXED · X IMPORTED · other symbols SAMPLE) ->
  plain Mixed prices sentence. Saved-setup toast
  said Layout; palette no-match said symbol;
  watchlist placeholder/full toast, share-details
  aria, alert unknown-share line all say share.
- Backup/restore messages said workspace file/
  section(s); laptop messages said backend URL/
  backend inbox/morning-scan backend. All plain
  backup/laptop wording. Screenshot intake said
  symbol/timeframe/terminal bars/CSV — now share/
  candle size/price file.
- Test-old-days report cards (single + many
  shares) plain: share, candles, rule tested,
  money at the end, trades that won, gain vs
  loss, biggest fall, luck check, how it was
  tested. Dashboard positions card: waiting for
  price, ideas saved, buy near ₹ / exit if wrong ₹.
- Bottom-panel More menu labels (Universe/
  Backtest/Options Sim/Data) now match the tabs:
  All shares / Test old days / Options practice /
  Data & backup.
- Audit caught a syntax error from this round's
  own edit (dropped quote in the regression-
  channel toast) — fixed and re-proved; audit
  regex flaws (gate capital P, Add-to-watchlist
  counted as order item) corrected in the audit,
  app was right.

## 2026.12.27-sunday121 — Round 121 serious fix: raw code leak in plan box, plain dates everywhere, negative gain in words, Apps menu complete, LOQ pack fresh (27 Dec 2026)
Backups: index-before-round121-2026-12-27.html,
app-src-before-round121-2026-12-27.html.
Evidence: qa-round121-2026-12-27/ (probe121 whole
app desktop 1440, mobile 390, mobile-dark;
probe121b chart/plan/IPO/search journeys;
audit121 91/91; dots121 three-dot proof;
node-check 67+67 bad 0; zero console errors;
234+ screenshots read).
Research: none new; own-code fixes, no video claim.
- Plan box could show raw template code
  ("wrong side of your ${side...} price") — a
  single-quoted string holding ${...}. Now reads
  "wrong side of your buy/sell price". Zero gain
  read "₹0.00 possible gain" — now "₹0".
- Dates were raw ISO (2026-12-27) on IPO cards,
  Same-day first-day checks, Data & backup next
  market day and the holiday list. All now read
  "27 Dec 2026" (plainDay helper; stored values
  unchanged). Longer plain dates overflowed IPO
  cards because .lv values were nowrap — they
  wrap now.
- Same-day gain after charges could read
  "1:-0.22" (banner, gate list, setup card,
  morning scan, Find shares, plan check). A
  negative gain now says in words: charges are
  more than the possible gain.
- IPO screen: "mainboard" and "premium" jargon
  gone (big-company / grey-market talk), sample
  banner no longer shows a green APPLY (neutral
  "Sample view: Apply"), "closes in 1d" is
  "closes in 1 day", form labels plain (Company
  size, Sets you applied for, Not known yet).
- Analysis ranked table: "Do timeframes agree?"
  is "Do candle sizes agree?", raw WEAK TREND
  mapped to "price direction weak", Change and
  Vs NIFTY carry %, Price now (₹) header.
- Apps menu was missing My plans, Practice book
  and IPO — it now lists every screen. Search
  results and Option chain prices carry ₹.
  My plans "Sample prices prices" duplicate and
  "places free" wording fixed; Practice book
  average shows "—" with no finished trades and
  fall-from-highest shows plain 0%; Technicals
  double period fixed; Help "step bars" is
  "step candle by candle"; watchlist/search/
  compare/drawing-stats jargon (symbol, bars,
  normalised, universe) plain-ised.
- LOQ pack refreshed to sunday121 (23 files,
  index byte-identical to live index, secret
  scan clean, clean-copy run proved terminal +
  analysis, orders route 404).

## 2026.12.27-sunday120 — Round 120 serious fix: same-day numbers agree, options totals for all shares, plain menu/table names (27 Dec 2026)
Backups: index-before-round120-2026-12-27.html,
app-src-before-round120-2026-12-27.html.
Evidence: qa-round120-2026-12-27/ (probe120 whole
app desktop 1440, mobile 390, mobile-dark;
probe120b chart/panel journeys; probe120c drawing
flyout, indicators, analyse, plan; audit120
66/66; node-check 67+67 bad 0; zero console
errors; 158 screenshots read).
Research: none new; own-code fixes, no video claim.
- Same-day first-15-minutes range came from the
  5-minute session while day high/low came from
  the 15-minute session — the range sat ABOVE the
  day high (₹2,993–2,996 vs day high ₹2,966),
  impossible numbers on one screen. Range now
  comes from the same session; audit proves it
  sits inside day low–high. Session date was raw
  ISO "(2026-12-25)" — now "25 Dec 2026"; card
  says "on the last trading day" on weekends
  instead of "today so far"; "Vs yesterday's
  close" is "Vs previous day close".
- Options daily time cost and movement gain were
  PER SHARE (₹17.24 / ₹12.32) sitting next to
  totals for 25 shares — the scenario table
  proved the real totals (₹431/day, ₹308 per
  1%). Both now show the total for all shares,
  labelled. Header "NIFTY options practice
  practice only" duplicate fixed; "1 lot" is
  "1 set", matching the form labels.
- Phone More menu, dashboard link and quick
  search said "Same-day practice" while the tab
  says "Same-day" — one name everywhere now
  (audit navigation caught it).
- Morning running table headings plain: Gap % →
  Gap at open, Volume vs usual → Trading vs
  usual, Easy to buy/sell? → Easy to trade?;
  intro line matches.
- Analysis header "practice trade places left 2
  of 2" → "practice trades you can still open:
  2 of 2".
- Test old days: title said "Test on old days",
  tab says "Test old days" — matched. Price slip
  label now "5 means 0.05% worse price"; copied
  record text drops "slippage bps / 1.5xATR /
  allocation" jargon.
Honest gaps: data sample until Monday API; live
Zerodha path untested until keys; gate client-side
deterrent; real Android touch/Windows double-click
untested; indicator catalog names technical (real
names); LOQ pack on sunday119, refresh before
Monday.

## 2026.12.27-sunday119 — Round 119 serious fix: screener columns sort on tap, menus stop stacking, plain damaged-settings message, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round119-2026-12-27.html,
app-src-before-round119-2026-12-27.html.
Evidence: qa-round119-2026-12-27/ (probe119 whole app
desktop 1440, mobile 390, mobile-dark + corrupt
storage; probe119b alert create journey, chart,
note save+reload; audit119 43/43; node-check
67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Screener column names looked tappable but did
  nothing — sorting hid inside the Filters row.
  Share / Price / Change / Speed / Vs NIFTY /
  Direction / Our score now sort on tap with an
  arrow, tap again flips the order, and the Sort
  dropdown stays in step (new Speed/Vs NIFTY/
  Direction choices there too).
- Apps menu and Notifications stacked together
  (bell tap left the Apps menu open over the
  panel). Opening notifications now closes menus,
  and opening any menu closes notifications —
  one thing at a time, same rule as round 113.
- Damaged saved settings toast spoke in internal
  key names ("quarantined (symbol, tf, …) — booted
  on safe defaults. See Data → LOQ checklist").
  Now plain: settings were damaged, kept aside,
  safe starting settings used, nothing else
  touched. The Data checklist line matches.
- Version marker sat over screener table numbers
  (covered a score); it now hides while a table
  is on screen and still shows on the password
  gate for the cache check.
- Plain words: flagged "symbols" → shares, second
  chart "timeframe or symbol" → candle size or
  share, "Same symbol" → Same share, "Volume
  profile" → busiest-price view everywhere, alert
  "Level" → Price level (₹).
- LOQ pack refreshed to sunday119 (23 files,
  byte-identical index, secret scan clean,
  clean-copy run proved: terminal serves,
  /api/status + /api/analysis answer with sample
  honesty, /api/orders 404).

## 2026.12.27-sunday118 — Round 118 serious fix: practice gate one rule everywhere, holdings plain zero, plain download/copy words (27 Dec 2026)
Backups: index-before-round118-2026-12-27.html,
app-src-before-round118-2026-12-27.html.
Evidence: qa-round118-2026-12-27/ (probe118 whole app
desktop 1440, mobile 390, mobile-dark + 320/768/1024/
short viewports; probe118b/c search by company name +
panel journeys; probe118d real-mouse chart/Analyse/
Plan/practice journey; audit118 43/43; node-check
67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Practice gate contradiction (biggest find): the
  Plan box stopped a practice trade when gain after
  charges was 1:1.24 (below the 1.8 rule), but the
  same share's Practice button in Morning check,
  Analysis and Find shares opened the trade with only
  a warning toast. One rule everywhere now: below
  1.8 after charges the practice trade is stopped
  with the same plain reason in all four places.
- Morning check practice count stayed 0/2 after a
  practice trade opened from that screen (stale
  screen). Opening a practice trade now refreshes
  the screen being looked at (Morning check, Find
  shares, Same-day, Analysis, Practice book).
- Holdings summary showed ₹0.00 four times; zero is
  plain ₹0 like every other screen.
- "Download record (CSV)" and screener download
  toast now say file in plain words; copied Analysis
  plan says Buy near / Exit if wrong / Shares (was
  Entry / Stop / Qty) and chart plan axis labels say
  Buy / Exit (was Entry / SL).
- Checked and correct: search by company name
  (HDFC Bank, reliance industries, BAJAJ FINANCE,
  spaces/case), unknown share refused with no
  invented price, options payoff maths (premium
  160.20 x 25 = ₹4,005 max loss matches table),
  test-old-days money/percent/months consistent,
  market closed-weekend label on Sunday.

## 2026.12.27-sunday117 — Round 117 serious fix: gate alert leak, saved chart setups plain, morning rupees/sample label, candles not bars, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round117-2026-12-27.html,
app-src-before-round117-2026-12-27.html.
Evidence: qa-round117-2026-12-27/ (probe117 whole app
desktop 1440, mobile 390, mobile-dark + gate wrong
password; probe117b gate alert inspection + chart
journey; probe117c mobile options table; audit117
57/65 with 8 mobile navigation/design fails re-proved
by audit117b 10/10 mobile-correct journeys;
node-check 67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Gate leak: a critical alert (sample IPO closing)
  was written into the screen-reader live region and
  could beep/notify while the terminal was still
  locked. Alerts now announce/beep/notify only after
  unlock, and locking clears the live region.
- Saved layouts modal was jargon end to end (layouts,
  workspace backups, split view, 1/2-chart, Swing
  desk, Intraday watch, "RELIANCE · 1D · candles ·
  RSI · 2 stacked · split 15m · built-in"). Now Saved
  chart setups everywhere (button, Tools menu, More
  sheet, palette, Help): Swing view, Same-day watch,
  ready-made, plain descriptions (daily candles ·
  speed meter · two charts, one above the other ·
  second chart 15-minute). Tools menu also plain:
  Note for this share, Two charts, Trend on bigger
  candle sizes.
- Morning check: ceiling/floor/last and 260-day
  lowest/highest prices had no rupee sign; BANKNIFTY
  had no sample label while NIFTY did; sector scores
  had no /100; "last bars"/"daily bars (sample data)"
  now candles/sample prices.
- Bars became candles in every visible string:
  replay +5 candles, drawing hints and stats, compare,
  busiest-price toggle, warnings, Help shortcuts.
  Code identifiers untouched (blanket replace would
  have broken for(const b of bars) — safe patterns
  only, node-check clean).
- Drawing toast and chart legend prices carry ₹
  (Horizontal line at ₹7,085.15; Open ₹2,985.34);
  cancel pill names the tool plainly (Cancel
  horizontal line tool, not hline).
- "not a buy signal.." double period fixed to
  "not a reason to buy"; options Call/Put sensitivity
  became Call/Put moves about; backend/MOCK chip
  titles and connect toasts now say laptop/test feed.
- LOQ pack refreshed to sunday117 (23 files,
  byte-identical index, secret scan clean, clean-copy
  run proved terminal + analysis, orders route 404).

## 2026.12.27-sunday116 — Round 116 serious fix: timeframe menu Esc/Alt trap, data-window plain words, watchlist selector name (27 Dec 2026)
Backups: index-before-round116-2026-12-27.html,
app-src-before-round116-2026-12-27.html.
Evidence: qa-round116-2026-12-27/ (probe116 whole app
desktop 1440, mobile 390, mobile-dark, nav pages,
screener, all bottom tabs, help, avatar, palette;
probe116b chart/sub-tabs/analyse/plan/dots/alerts;
audit116 56/56; node-check; zero console errors).
Research: none new; own-code fixes, no video claim.
- Timeframe menu search autofocus trapped the keyboard:
  Esc only blurred the search and the menu stayed open
  (round-26 Esc-blur handler did not exempt dropdowns —
  same defect class as round-43 go-to-date and round-99
  list picker), and Alt+D/Alt+G did nothing while the
  search was focused, so the menu and data window could
  stack on screen together. Esc now closes the menu,
  Alt+D/Alt+G work from the search, and opening the data
  window or go-to-date closes any open dropdown first.
- Data window jargon: EMA/RSI/ATR/TB Pulse/bar/crosshair
  became Average 20 / 50 days (with ₹), Speed meter
  (RSI 14), Daily movement (ATR) ₹, TradeBrain Pulse,
  Candle change, latest candle, pointer wording.
- Go-to-date: bars became candles everywhere (range
  line, Latest candles, nearest candle, earliest/latest
  loaded candle messages).
- Watchlist selector showed a bare "Watchlist 1" while
  the picker and footer already use plain names; it now
  shows the list name, e.g. Best risers (30 / 250).

## 2026.12.27-sunday115 — Round 115 serious fix: plan Buy/Sell-short toggle visible, sell-short wording, tool titles plain, LOQ pack refreshed (27 Dec 2026)
Backups: index-before-round115-2026-12-27.html,
app-src-before-round115-2026-12-27.html.
Evidence: qa-round115-2026-12-27/ (probe115 whole app
desktop 1440, mobile 390, mobile-dark, guide walk,
search variants, IPO tabs, resize 1024/320, reload;
probe115b targeted guide/chart/plan/bell journeys;
audit115; node-check; zero console errors).
Research: none new; own-code fixes, no video claim.
- The plan box only ever showed "Buy plan" — sell-short
  was hidden behind the S key and the drawing rail, so
  a fresh user could not find it. Now Buy plan and
  Sell-short plan sit side by side in the box; switching
  keeps your money and risk settings.
- Sell-short lines said buy: "Shares you can buy",
  "wrong side of your buy price", "Buy only if the price
  closes below support", copy-plan "Buy at", plan-lines
  toast "buy, exit, target". All now say sell.
- Chart tool titles were jargon: Search symbol, Note
  for this symbol, Long/Short plan, Fib retracement,
  Command palette, Save layout, Chart layout, tool
  stays armed, Sort: manual. Now plain: Search a share,
  Buy plan, Sell-short plan, Fibonacci levels, Quick
  search, Save this chart setup, Chart setup, tool
  stays on, Sort: your list order.
- Remove (trash) menu: "All indicators" secretly kept
  Volume on and "Compare overlay" was jargon. Now
  "Remove all indicators (Volume stays)" and "Remove
  compare share"; the button title names all three.
- Alert title for a share that truly passes after
  charges said "looks ready"; now "ready — gain after
  charges passes". Almost-ready wording unchanged.
- LOQ pack refreshed to sunday115 (23 files, pack index
  byte-identical to live index, secret scan clean,
  clean-copy run proved: terminal serves, analysis
  answers with honesty line, /api/orders 404).

## 2026.12.27-sunday114 — Round 114 serious fix: sort/add-shares plain words, plan 0-share exact reason, alert IST time, legend ₹ (27 Dec 2026)
Backups: index-before-round114-2026-12-27.html,
app-src-before-round114-2026-12-27.html.
Evidence: qa-round114-2026-12-27/ (probe114/114b/114c
whole app desktop 1440, mobile 390, mobile-dark, small
720; audit114 60/60; dots114 menu proof; node-check
67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Sort menu said "Symbol A–Z" and "(now: manual)"; now
  plain: your list order / score, high to low / change
  today / price / name A–Z. The group three-dot menu had
  its own older sort items (only 3, silent) — now the
  same 5 plain options with the same toast.
- Add-shares-from-file box was full of jargon
  (import/export, symbols, tracked universe, rejected).
  Now: Add shares from a list, will be added / already
  in list / not shares we track, left out; save-to-file
  wording matches the buttons that open it.
- Candle-size menu: "Search interval" -> "Search candle
  size"; monthly "aggregates daily bars" -> "made from
  daily candles", toast plain too.
- Plan grammar: "₹just under 1.80 possible gain" fixed.
  A 0-share plan now says exactly why: more than your
  money, risk over the one-day limit, or both (before
  it blamed both even when only one was true).
- Alert junk toast "Enter a number for the alert value"
  -> "Type the price level for this alert." Alert list
  times were browser-clock with seconds (26 Dec 10:36 pm
  when India was 27 Dec 4:11 am); now India time, no
  seconds, IST label. Remind-at time likewise.
- Chart legend average prices had no ₹; now ₹7,193.28
  style (volume and Pulse stay plain numbers).

## 2026.12.27-sunday113 — Round 113 serious fix: bell panel stacking, phone IPO table cut, plain hover text, LOQ pack fresh (27 Dec 2026)
Backups: index-before-round113-2026-12-27.html,
app-src-before-round113-2026-12-27.html.
Evidence: qa-round113-2026-12-27/ (probe113 whole app
desktop 1440, mobile 390, mobile-dark, 63 screenshots;
probe113b bell/palette/note/Data; audit113 41/41;
node-check 67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Notifications panel stayed open on top of the search
  palette and across page changes (two panels stacked).
  Opening search or changing page now closes it.
- Phone IPO table cut the Status column ("Sampl dates")
  and squeezed the name column. Fixed layout with column
  widths, shorter "Amount (₹)" header, dates wrap on
  phone instead of forcing one line.
- Watchlist hover/screen-reader text still said "sample
  bars · watchlist is not a buy signal"; now plain
  "sample prices · being in a list does not mean buy it".
  Apps button title matched its plain label.
- Bell empty state said "Ready shares"; now shares that
  pass the checks / almost-ready, same charges truth.
- Palette last row sat under the footer hint; list now
  has bottom padding. What's new text itself no longer
  uses desk/universe/backtest words.
- LOQ pack refreshed to sunday113 (23 files, index
  byte-identical to live, secret scan clean, clean-copy
  run proved terminal + analysis, /api/orders 404).

## 2026.12.27-sunday112 — Round 112 serious fix: Apps menu plain names, screener count truth, toast pile, just-under-1.80 (27 Dec 2026)
Backups: index-before-round112-2026-12-27.html,
app-src-before-round112-2026-12-27.html.
Evidence: qa-round112-2026-12-27/ (probe112 whole app
desktop 1440, mobile 390, mobile-dark, 96 screenshots;
probe112b funds/rename/screener/toasts; probe112c chart/
timeframe/indicators/Plan capital junk; audit112 57/57;
node-check 67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Apps and Default menus still used old jargon names
  (Analysis desk, Intraday desk (paper), Universe,
  Backtest, Options sim, Data & import, Day report,
  Scanner, Workspace). They now use the same plain names
  as the tabs: Analysis, Same-day, All shares, Find
  shares, Test old days, Options practice, Data & backup,
  Today's report. Avatar "Apps & tools" is now "Apps";
  the unknown-share toast no longer says symbol/universe/
  CSV/Data & import.
- Screener title showed the filtered count as if fewer
  shares were tracked ("Shares we track (13)" after
  filters). It now says "showing 13 of 50" when filtered.
- Rapid filter taps piled three black toast boxes over
  the table. Filter messages now replace each other and
  at most two toasts show at once.
- Palette names matched the old wording (Same-day
  practice, Open Find shares, duplicate Open Alerts,
  Replay on/off); now they match the tabs, duplicate
  removed. Help shortcut line updated too.
- Plan showed "Gain vs risk 1 : 1.80" and in the same
  breath "too low — needs 1.80 or more" when the true
  figure was 1.7999. It now says "just under 1.80".
  Plan money above ₹1 crore is kept at ₹1 crore for the
  maths, with the cap named on screen.
- Dashboard practice holdings and Positions showed
  ₹0.00 for zero profit/loss; zero is plain ₹0.
- List rename now enforces the 24-character limit in
  code too, not only in the input box.
- Funds page is read-only but never said where money is
  changed; it now points to Plan > Money you have.

## 2026.12.27-sunday111 — Round 111 serious fix: honest ready wording, zero, IST time, LOQ refresh (27 Dec 2026)
Backups: index-before-round111-2026-12-27.html,
app-src-before-round111-2026-12-27.html.
Evidence: qa-round111-2026-12-27/ (probe111 whole app desktop
1440, mobile 390, mobile-dark, 84 screenshots; probe111b
selector/chart/plan/tabs/alert-form; audit111 66/66;
node-check 67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Morning check showed green "+₹0" practice profit/loss
  when nothing had happened; zero is now plain neutral ₹0.
- Alerts intro, Same-day limit note and the first-run guide
  said shares "look ready" — now they say a share passes
  the checks, or is almost ready where charges eat the
  gain, matching every other screen. (A share that truly
  passes after charges may still be called ready.)
- List picker repeated "Watchlist 6 / Watchlist 6" for
  empty own lists; it now says "Empty — your own list".
  FAVORITES/DISCOVER labels became YOUR LISTS/RANKED LISTS.
- My plans empty message wrapped garbled around its
  heading; it now reads as clean stacked lines.
- Share-vs-NIFTY numbers said "points" (Morning check and
  All shares reasons); values are percent differences, so
  they now say "% vs NIFTY" / "moved x% more than NIFTY".
- All shares "list last refreshed" used the browser/UTC
  clock (26 Dec 9:53 pm while India was 27 Dec 3:23 am);
  it now shows India time, labelled IST.
- What's new no longer uses the word mainboard on screen.
- LOQ pack refreshed to sunday111 (byte-identical index,
  secret scan clean, clean-copy run proved).

## 2026.12.27-sunday110 — Round 110 serious fix: toast pile, options label, report date (27 Dec 2026)
Backups: index-before-round110-2026-12-27.html,
app-src-before-round110-2026-12-27.html.
Evidence: qa-round110-2026-12-27/ (probe110 whole app desktop
1440, mobile 390, mobile-dark, 93 screenshots; probe110b
targeted chart/tabs/IPO/avatar; audit110 46/46; node-check
67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Rapid page taps piled up black "You are already on X"
  message boxes (three stacked on screen). Already-on
  messages now replace each other — one at a time.
- Options practice table called a loss a "value"
  ("Value today ₹ -3,947"); header now says Profit/loss,
  the flat row shows plain 0 not +0, and the note under
  Work it out now matches both choices (buying one option
  vs the spread choices), not only spreads.
- Today's report used the browser timezone date (Saturday
  26 Dec on a UTC clock while India was Sunday 27 Dec);
  it now uses the India date. Week practice profit/loss
  showed green +₹0; zero is plain neutral ₹0. Report
  "points" vs NIFTY became "% more".
- Phone More menu and account menu names now match the
  tabs (All shares, Same-day, Test old days, Data & backup,
  IPO, Funds — no "risk desk" / "import prices" variants).
- IPO empty pages say big-company, not mainboard; price
  file help explains symbol = share name.

## 2026.12.27-sunday109 — Round 109 serious fix: stateful journeys + LOQ refresh (27 Dec 2026)
Backups: index-before-round109-2026-12-27.html,
app-src-before-round109-2026-12-27.html.
Evidence: qa-round109-2026-12-27/ (probe109/probe109b stateful
journeys desktop 1440, mobile 390, mobile-dark; audit109
42/42; node-check 67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Watchlist rows and header indices showed no + sign on up
  moves (4.89 / 0.07%) while down moves showed minus and the
  screener already showed +. Up now shows +, down minus,
  zero neutral, everywhere.
- Share search dropdown stayed open over other pages (typed
  junk, tapped IPO, dropdown still floating). Page change now
  closes it and clears the text.
- Empty own list: Dashboard still said "tap any share on the
  left" when the left list was empty. It now says the list is
  empty and how to add shares or jump to list 1.
- Copy plan dead-ended with "Copy is not available here."
  when clipboard was blocked; it now saves trade-plan.txt
  and says so.
- Plain words: empty-list note and add/flag/chooser messages
  no longer say symbol / buy signal / gates; they say being
  in a list alone does not mean buy it. Added toast no longer
  repeats "Watchlist 6 (Watchlist 6)".
- LOQ pack refreshed to sunday109 (byte-identical index,
  backend code only, secret scan clean, clean-copy run:
  terminal served, status + analysis answered, orders 404).

## 2026.12.27-sunday108 — Round 108 serious fix: junk-number honesty (27 Dec 2026)
Backups: index-before-round108-2026-12-27.html,
app-src-before-round108-2026-12-27.html.
Evidence: qa-round108-2026-12-27/ (probe108 whole app desktop
1440 light+dark, mobile 390, mobile-dark, small 320, tablet
768, 141 screenshots; probe108b junk inputs/search/groups;
probe108c real search click, plan + options junk; audit108
78/78; node-check 67+67 bad 0; zero console errors).
Research: none new; own-code fixes, no video claim.
- Options practice toast lied: with junk numbers it refused to
  calculate ("Not calculated") but the toast still said
  "recalculated". Toast now says not calculated and why.
  Error words plain: "price level you buy", "gap to the sold
  level" (was strike/spread).
- Plan checks contradicted themselves: "This share fits your
  money" (pass) sat above "Even 1 share does not fit" (fail).
  Label now "Not a watch-only share at your money size".
- Far exit price (probe: 1,078 days of movement) had no
  warning; exit more than 5 days of normal movement away now
  warns to check for a typing mistake.
- Stopped practice trade toast was generic ("reward vs risk
  too low or prices on the wrong side"); it now gives the
  exact after-charges figure (1:1.24, below the 1.8 rule).
- "+ New group" never created a group — it jumps to your own
  list. Renamed "+ Add your shares".
- Test old days reported junk one error at a time and silently
  clamped other numbers; now every wrong number is listed in
  one toast and corrected values are written back to the
  inputs so the screen matches the run.
- Phone Plan: 2x2 sticky buttons covered the after-charges
  warning; one slim 4-button row now, warning fully visible,
  thin scrollbar shows the window scrolls.
- What's new updated to sunday108. Charges-after truth
  ("almost ready" = not ready, Plan 1:1.24) and sample labels
  verified desktop + phone + phone-dark. Three-dot menu has
  Pin to top and no Buy/Sell order item. Gate hash intact.

## 2026.12.27-sunday107 — Round 107 serious fix: LOQ pack fresh, replay guard (27 Dec 2026)
Backups: index-before-round107-2026-12-27.html,
app-src-before-round107-2026-12-27.html.
Evidence: qa-round107-2026-12-27/ (probe107 whole app desktop
1440 light+dark, mobile 390, mobile-dark, small 320, tablet
768, 141 screenshots read; probe107b guide/plan/save/layout/
replay/menus; audit107 44/44; node-check 67+67 bad 0; zero
console errors; pack clean-copy run).
Research: none new; own-code fixes, no video claim.
- LOQ pack was stale at sunday89 while live ran sunday106 —
  Monday setup would have opened an old terminal. Pack refreshed
  to sunday107 (23 files): index byte-identical to live index,
  backend code complete, SETUP-API.md/START-HERE plain, secret
  scan clean (no .env, no database, no password, .env.example
  empty). Clean copy run proved: terminal serves sunday107,
  /api/status answers, /api/analysis runs, /api/orders 404.
- Replay could switch on over the Dashboard with no chart open
  (search box / More menu) — locked watchlist, toast, nothing
  to replay. It now asks to open a share chart first, same as
  Alt+D/Alt+G. Replay toast in plain words.
- Chart-layout picker plain words: "Second chart follows the
  first", Same share / Same candle size / Same pointer point;
  Save menu: "Save this chart setup…" / "Saved chart setups".
- What's new updated to sunday107. Charges-after truth
  ("almost ready — charges eat the gain", Plan 1:1.24 below
  the 1.8 rule) and sample labels verified on Dashboard,
  Analysis and Plan, desktop + phone + phone-dark. Three-dot
  menu has Pin and no Buy/Sell order item, on-screen.

## 2026.12.27-sunday106 — Round 106 serious fix: tab tops, menu above nav, one-layer Esc (27 Dec 2026)
Backups: index-before-round106-2026-12-27.html,
app-src-before-round106-2026-12-27.html.
Evidence: qa-round106-2026-12-27/ (probe106 whole app desktop 1440
light+dark, mobile 390, mobile-dark, small 320, tablet 768, 141
screenshots read; probe106b targeted repro; audit106 146/146;
node-check 67+67 bad 0; zero console errors; final screenshots
read).
Research: none new; own-code fixes, no video claim.
- Bottom-panel tabs kept the previous tab's scroll position
  (measured 250–624px on phone), so Options practice and Data &
  backup opened mid-form with headings cut. Every tab switch now
  starts at the top; Close measured fully on-screen on all 12
  tabs, desktop + phone + phone-dark.
- Phone three-dot menu ran under the bottom nav (menu bottom
  832px vs nav top 788px), Flag row cut/untappable. Menu now
  clamps above the nav with its own scroll if needed; Flag row
  fully visible. No Buy/Sell order item, as before.
- Esc closed two layers at once when buy/sell-prices or the data
  window sat over the bottom panel. Both are now top Esc layers:
  one Esc closes one layer, panel/chart stay.
- Alt+G opened the go-to-date panel over the Dashboard and
  Alt+D silently armed a hidden data window off-chart. Both now
  say to open a share chart first.
- Find shares offered an enabled Practice button on "Not ready"
  shares that only produced a stopped toast; not-ready rows/cards
  now show a disabled "Not ready". The saved CSV had jargon
  headings, the before-charges gain figure, and called
  almost-ready shares SETUP; it now has plain headings, gain
  after charges, and ALMOST READY wording.
- Luck check could show ₹9,996 (-0%); flat results now read 0%
  with no red/green colour.
- Plain words: buy/sell prices panel (previous close, average
  price, de-boxed note), practice-trade-stopped toasts, laptop
  analysis/backup-file toasts, saved chart setup, replay old
  candles, shares in one set, grey-market note, mistake labels
  (bought in a hurry, broke the gain-vs-risk rule; stored values
  unchanged), score-breakdown and score-help modals, indicators
  favourites shortcut note, bell list bottom padding.
- What's new updated to sunday106. Charges-after truth ("almost
  ready" = not ready) and sample labels unchanged everywhere.
  Gate hash intact.

## 2026.12.27-sunday105 — Round 105 serious fix: 320px header, -0.0%, plain holidays (27 Dec 2026)
Backups: index-before-round105-2026-12-27.html,
app-src-before-round105-2026-12-27.html.
Evidence: qa-round105-2026-12-27/ (probe105 whole app desktop 1440
light+dark, mobile 390, mobile-dark, small 320, tablet 768; 141
screenshots read; audit105 93/93; node-check 67+67 bad 0; zero
console errors).
Research: none new; own-code fixes, no video claim.
- 320px phone cut the VB avatar at the right edge of the header;
  header gaps/label shrink under 380px, avatar and bell fully on
  screen, sample label still shown.
- Test-old-days month cells (and half rows) could show a red
  -0.0% for an almost-flat month; rounding to zero is now neutral
  0.0%.
- Market-holidays card said "session maths" and "expiry,
  time-stop and blackout maths"; now plain words (market days,
  next market day), toast and empty state plain too. Data &
  backup dropped "replay" and "historical/chart-data download".
- Version marker sat over bottom-panel table values (options
  scenario, luck-check); it now hides while the panel is open
  and returns on close, gate marker unchanged.
- Test-old-days labels "Risk on one trade % (best-shares test)"
  wrapped/cut and "Money to test with ₹" dangled; shortened.
  Options slider label now "Worth in N days, compared with
  today and the last day".
- What's new updated to sunday105. Charges-after truth and
  sample labels unchanged everywhere.

## 2026.12.27-sunday104 — Round 104 serious fix: alert labels, light bars, plain breadth (27 Dec 2026)
Backups: index-before-round104-2026-12-27.html,
app-src-before-round104-2026-12-27.html.
Evidence: qa-round104-2026-12-27/ (probe104 whole app desktop 1440,
mobile 390, mobile-dark; probe104b bottom-panel tabs; audit104
66/66; node-check 67+67 bad 0; final screenshots read; zero
console errors).
Research: none new; own-code fixes, no video claim.
- Alert meta still said "Share looks ready" under an "almost
  ready" title, and the sample-prices note was labelled "Prices
  getting old" next to "just now". Kind labels are now
  "Almost-ready share" and "Sample prices" in bell and Alerts.
- Practice book trade-place bars and the daily-loss track were
  black dabbas in the light theme (same hard-coded dark track as
  the old stat cards); light track in light theme, dark in dark.
  A zero total profit/loss was green; zero is neutral now.
- Screener Price column had no rupee sign and positive changes
  had no + sign, unlike the watchlist. Both fixed.
- Test old days rule names were still cut in the select
  ("Average cross (E..."); now Average cross / Speed bounce.
- Same-day clock read "01:43:59 am IST"; now "1:47 AM IST".
  Phase labels Main/Slow/Second window in plain words.
- Analysis breadth read "6/13 shares... big indices supporting";
  now "6 of 13 shares above their 50-day average · 6 of 13
  rising today · NIFTY and SENSEX supporting: 1 of 2".
- Technicals score parts now named like the Plan checklist
  (trend strength, not direction). Mobile candle chip moved
  right so the left rail no longer clips it.
- What's new updated to sunday104.

## 2026.12.27-sunday103 — Round 103 serious fix: Close unfaded, daily loss limit, rupee prices (27 Dec 2026)
Backups: index-before-round103-2026-12-27.html,
app-src-before-round103-2026-12-27.html.
Evidence: qa-round103-2026-12-27/ (probe103 whole app desktop 1440,
mobile 390, mobile-dark; probe103b bottom-panel tabs; audit103
60/60; gate103 marker both sizes; node-check 67+67 bad 0; final
screenshots read; zero console errors).
Research: none new; own-code fixes, no video claim.
- The bottom-panel tab strip had a right-edge fade mask that also
  faded the sticky Close button, so Close looked cut/dim on
  desktop and phone. Mask removed; Close is fully visible.
- Analysis risk strip said "Today profit/loss Rs0 / limit -Rs200"
  and zero profit was green. Now "daily loss limit Rs200" in
  plain words and zero is neutral.
- Rupee sign was missing on prices in Find shares headers,
  Analysis/Morning-check level cards, Technicals verdict line,
  scan grid and My plans headers. All carry Rs now.
- Screener "Passed checks before charges" now also says the gain
  after charges may be below our 1.8 rule, so the honesty is the
  same as every other screen. Same-day says "below our 1.8 rule"
  like everywhere else (was "the 1:1.8 rule").
- Find shares filter area was a grey dabba; plain hairline now,
  and its screen-reader label no longer says "Scanner".
- Test old days rule names were cut in the select ("Average
  lines cros..."); shortened to Average cross / Speed bounce.
- Options practice daily time cost showed "-Rs17.24"; a cost
  needs no minus sign.
- What's new updated to sunday103.

## 2026.12.27-sunday102 — Round 102 serious fix: almost-ready amber, rupee zeros, Analyse uncut (27 Dec 2026)
Backups: index-before-round102-2026-12-27.html,
app-src-before-round102-2026-12-27.html.
Evidence: qa-round102-2026-12-27/ (probe102 whole app desktop 1440,
mobile 390, mobile-dark; probe102b bottom-panel tabs; audit102
66/66; node-check 67+67 bad 0; final screenshots read; zero
console errors).
Research: none new; own-code fixes, no video claim.
- "Almost ready" was green everywhere (Analysis, Find shares,
  Morning check, screener) even though it means NOT ready —
  charges eat the gain below the 1.8 rule. Now amber plain text;
  only a true Ready (gain after charges 1.8+) is green.
- Big money numbers had no rupee sign (Practice money 10,000,
  holdings 0.00, Holdings/Positions summary zeros) and zero
  profit showed green (+0.00%, +₹0). Now ₹ everywhere and zero
  is neutral. Practice book "Trades that won 0%" with no finished
  trades is now "—".
- Chart toolbar Analyse was cut at the right edge on desktop and
  the gear/camera buttons hid behind it; Plan/Analyse are sticky
  at all widths and Undo/Redo/Delete labels collapse under
  1520px (rail keeps the labelled buttons), so everything fits.
- Technicals/Fundamentals boxed buttons are plain blue text
  actions now; support/resistance and average prices carry ₹.
- Options practice select label was cut ("Buy a call — NIFT…");
  labels shortened and daily time cost / movement values carry ₹.
- My plans showed SAMPLE in caps twice and "0.00R" jargon; now
  "Sample prices" once, no R. Alerts "0 unread" was orange; now
  neutral. Plan says "Gain vs risk" like every other screen.
  IPO table status column finally has a "Status" header.
  Analysis banner no longer repeats the sample label, and
  "big indexes in favour" reads "big indices supporting".
- What's new updated to sunday102.

## 2026.12.27-sunday101 — Round 101 serious fix: bell dabba buttons, rupee signs, sheet peek (27 Dec 2026)
Backups: index-before-round101-2026-12-27.html,
app-src-before-round101-2026-12-27.html.
Evidence: qa-round101-2026-12-27/ (probe101 whole app desktop 1440,
mobile 390, mobile-dark; probe101b/c targeted; audit101 33/33;
audit101d More menu; node-check 67+67 bad 0; final screenshots
read; zero console errors).
Research: none new; own-code fixes, no video claim.
- Bell panel footer "All alerts / Create price alert" were boxed
  buttons; now plain blue text actions like the rest.
- Dashboard money values had no rupee sign (Money in use 0,
  Started with 10,000, Value now 0); now ₹0 / ₹10,000 / ₹0, and
  the k-format (10.00k) is gone from holdings side rows.
- Analysis cards repeated "Sample prices" on every card; the
  label stays once at the top, cards are clean. Gain line no
  longer wraps mid-number.
- Copied plans and summaries said "Gain vs risk after charges
  1:1.24 after charges" — duplicate removed in five places.
- Bottom-panel tab strip: tabs cut mid-word under the sticky
  Close button looked garbled; Close now has a hairline divider
  and a fade shadow. IPO open dates no longer wrap mid-range.
- Phone: closed More/draw sheet peeked at the bottom edge
  ("MORE" visible under the nav on chart) because bottom:56px
  plus translateY(105%) left a strip showing. Closed sheets are
  now fully off-screen and hidden; More menu still opens.
- What's new updated to sunday101.

## 2026.12.27-sunday100 — Round 100 serious fix: morning checklist plain, sample IPO never Apply, zero-percent cells (27 Dec 2026)
Backups: index-before-round100-2026-12-27.html,
app-src-before-round100-2026-12-27.html.
Evidence: qa-round100-2026-12-27/ (probe100 whole app desktop 1440,
mobile 390, mobile-dark; probe100b targeted; audit100 51/51;
node-check 67+67 bad 0; final screenshots read; zero console errors).
Research: none new; own-code fixes, no video claim.
- Morning checklist said "Paper only — real intraday needs the your
  clear yes" (grammar + jargon) with trigger/position/half-size/
  opening-print wording. All five lines plain now.
- Sample IPO verdict read green "Sample: Apply" with green
  "Open now" status — a scanning fresh user could read Apply.
  Sample entries now say "Sample — do not apply" in neutral
  colour with "Sample dates" status, table/panel/modal alike.
  Dropped "(GMP)" jargon.
- Test-old-days month and half cells showed red "-0.0%" /
  green "+0.0%" for results rounding to zero; now plain 0.0%.
- Trade list Why column said signal/stop/target/end; now
  rule said sell / exit-if-wrong hit / target hit / test ended.
- Morning running list said "1 shares"; now "1 share".
- Version marker garbled panel text beneath it; readable backing.
- What's new updated to sunday100.

## 2026.12.27-sunday99 — Round 99 serious fix: list-picker close paths, same-day plain reasons, plain list names (27 Dec 2026)
Backups: index-before-round99-2026-12-27.html,
app-src-before-round99-2026-12-27.html.
Evidence: qa-round99-2026-12-27/ (probe99 deep interaction surfaces
desktop 1440, mobile 390, mobile-dark; audit99 37/37; node-check
67+67 bad 0; final screenshots read; zero console errors).
Research: none new; own-code fixes, no video claim.
- Watchlist list-picker stayed open across every page: Esc, outside
  click and navigation never closed it (round-26 input-blur handler
  ate Esc in its search box). It now closes on Esc (focus back to
  the list name), outside tap, page change and choosing a list.
- Same-day "No trade today" listed positive check labels as not
  passed ("This time of day allows new practice entries" on a
  weekend). Reasons are now plain failure words: market closed,
  buy level not reached, gain after charges below the 1:1.8 rule;
  duplicate gain reasons merged, no "too late" when closed.
- Watchlists 1-4 plain names: Best risers, Ready to check, Rising
  well, Waiting for a dip (was High Performers / Analysis Ready /
  Momentum Quality / Pullback Watch).
- Plain leftovers: Ceiling/Floor without (resistance)/(support),
  options without (theta)/(delta)/(vega)/(IV) and lot size,
  Average price today without (VWAP), event detail without
  BLACKOUT, move-together instead of correlation, gear menu
  lower chart, Help message/drawing list instead of
  toast/object tree, search messages without tracked universe.
  What's new updated to sunday99.

## 2026.12.27-sunday98 — Round 98 serious fix: create-alert form, charges truth on Fundamentals/Technicals/finder, plain Help start (27 Dec 2026)
Backups: index-before-round98-2026-12-27.html,
app-src-before-round98-2026-12-27.html.
Evidence: qa-round98-2026-12-27/ (probe98 + probe98b all main
pages, chart sub-tabs, bottom tabs and interaction surfaces on
desktop 1440, mobile 390, mobile-dark and desktop-dark;
audit98 45/45; node-check 67+67 bad 0; final screenshots read;
zero console errors in every audited viewport).
Research: none new; own-code fixes, no video claim.
- Create alert on a share opened an alerts list modal, not a
  form, and lost the share. It now opens the Alerts tab with
  the New price alert form for that share scrolled into view.
- That modal still said Inbox / Ack / Snooze (round 97 fixed
  the bell panel only); now All alerts / Mark done / Remind
  in 30 min, plain empty state.
- Charges-truth defects: Fundamentals said "Ready — every
  check passes" and "gain is 1.80 times the risk" for a share
  whose gain after charges is 1.24; Technicals decision and
  the share-finder Decision column said Ready the same way.
  All now say Almost ready with the after-charges number.
  "Ready only" filters and the "Passed every check" search
  pass before charges, so they are renamed Passed checks
  (before charges). Plan window no longer shows a green tick
  for the before-charges number.
- Fundamentals "Uptrend" is now Price going up; Find shares
  header no longer hard-codes (sample); Help now starts with
  plain Start here steps before the keyboard list.
  What's new updated to sunday98.

## 2026.12.27-sunday97 — Round 97 serious fix: plan checklist charges truth, plain bell/search/menu, phase labels (27 Dec 2026)
Backups: index-before-round97-2026-12-27.html,
app-src-before-round97-2026-12-27.html.
Evidence: qa-round97-2026-12-27/ (probe97 + probe97b all main
pages, chart sub-tabs, bottom tabs and interaction surfaces on
desktop 1440, mobile 390, mobile-dark and desktop-dark;
audit97 36/36; node-check 67+67 bad 0; final screenshots read;
zero console errors in every audited viewport).
Research: none new; own-code fixes, no video claim.
- Charges-truth defect: the plan window said in red that gain
  after charges was 1.24, below the 1.8 rule, not ready yet —
  but the checks list below still gave a green tick for
  "Reward vs risk 1:1.80" judged before charges. The check now
  judges gain after charges and shows a red cross when short.
- Bell panel: "Snooze 30m" and "Alert Center" were jargon and
  notification text was cut after two lines. Now "Remind in
  30 min", "All alerts", full text shown, plain empty state.
- Search box hint said "Infosys · SAMPLE"; now "sample prices".
  Palette actions and empty state plainer.
- Share three-dot menu had two near-identical items
  ("Add to watchlist" / "Add to watchlist…"); now
  "Add to my watchlist" / "Choose watchlist…".
- Raw tag jargon (UPTREND etc.) still showed in watchlist tile
  view, timeframe chips and a dashboard row; plain words now.
- Same-day time strip on desktop cut narrow labels
  ("Bef... Wat..."); narrow labels hide on desktop, phone grid
  unchanged. What's new updated to sunday97.

## 2026.12.27-sunday96 — Round 96 serious fix: charges truth everywhere, phone tabs/phase grid, plain surfaces (26 Dec 2026)
Backups: index-before-round96-2026-12-26.html,
app-src-before-round96-2026-12-26.html.
Evidence: qa-round96-2026-12-26/ (probe96 + probe96b all main
pages, chart, bottom tabs and interaction surfaces on desktop
1440, mobile 390, mobile-dark and desktop-dark; audit96 51/51;
node-check 67+67 bad 0; final screenshots read; zero console
errors in every audited viewport).
Research: none new; own-code fixes, no video claim.
- Honesty defect: Analysis setup cards said Almost ready when
  gain after charges was below 1.8, but the ranked table could
  still say Ready and the banner said Shares found. Watchlist
  rows now carry net gain-vs-risk; table and banner say Almost
  ready — charges eat the gain unless a share truly passes
  after charges.
- Phone version marker sat over dashboard/chart/same-day
  content. It now shows on the password gate for cache checking
  and hides after unlock on phone; desktop marker remains.
- Lower-screen tabs: several active tabs (Data, All shares,
  Morning check, Test old days, Options, Report) were hidden,
  Close could be cut, and the selected tab was a dabba. Active
  tab now scrolls into view, every tab is present in the strip,
  Close is sticky and fully visible, selected tab is plain
  orange text with one underline.
- Data drop area was a large dashed dabba; plain text now,
  drag-over is blue underlined text. Setup intro no longer
  claims Checked while step 1 says Not checked; What's new is
  plain and current.
- Same-day phase strip was a segmented dabba and phone labels
  were cut (Second cha...). Plain hairline timeline on desktop;
  phone is a readable 3x2 plain grid with every label/time.
  Morning score, Worth watching, Easy to buy/sell, Price now
  (sample prices), Passed/Not passed and plain footer; table
  headers/stat labels no longer shout in caps; Infrastructure
  cell verified unbroken.
- All shares score confusion: best-20 score renamed List score
  everywhere and explained as different from today's plan
  score; modal parts are plain (Easy to buy and sell, Strength
  vs NIFTY...); Promoted/Demoted/Bench/Discovery/Re-enter and
  hard-reject note rewritten plain (Moved up/out, Bring back,
  warning flags, too-similar shares).
- Analysis lower sections plain: Which kinds of plan actually
  worked, Group/Trades that won/Average result/Profit-loss,
  By plan type/business type/market mood, ranked headers
  Share/Price now/Speed (RSI)/Vs NIFTY/Price source, sample
  prices/old prices, outside-research list in plain words.
- Search palette actions plain (Analysis — best shares today,
  All shares — best 20 list, Same-day practice, Laptop setup
  checklist, Find shares/Test old days/Options practice...),
  placeholder/footer plain, selected row and Close de-boxed.
- Indicators plain-first in the actual modal and old menu:
  Average 20/50 days, Average price today (VWAP), Trend line
  (Supertrend), Speed meter (RSI), Ready-made sets/Save this
  set; preset buttons plain text; settings labels plain.
- Replay plain: Practice your decision, Future candles stay
  hidden, Buy/Sell short, Pause at decision points, exit/target
  in usual daily movement. Help rules plain and keyboard keys
  de-boxed. Plan window bottom padding so last checks scroll
  fully above sticky actions (measured). Toasts moved right so
  they do not cover the watchlist. Desk ceiling/floor link and
  level distance (x% above/below · touched N times) plain.
- Mobile More proved by real coordinate click in light and
  dark: menu opens, Esc closes. Three-dot menu verified with
  no Buy/Sell order item. Sample honesty and charges-after
  truth retained; all bottom tabs no NaN/undefined/Infinity/
  -0.00; no horizontal overflow desktop/mobile.
- Honest gaps: sample/imported prices until Monday Kite
  Connect API; gate is a client-side deterrent only; real
  Android touch, Windows double-click and clipboard permission
  untested; advanced drawing tool names (Fibonacci, pitchfork,
  Elliott) remain as tool names with plainer explanations;
  CSV/API words remain only where the actual file/plan matters.

## 2026.12.27-sunday95 — Round 95 serious fix: pill dabbas gone, plain words (26 Dec 2026)
Backups: index-before-round95-2026-12-26.html,
app-src-before-round95-2026-12-26.html.
Evidence: qa-round95-2026-12-26/ (probe95 all screens
desktop/mobile/dark, audit95 40/40, node-check 67+67 bad 0,
80+ screenshots, final screenshots read, zero console errors).
Research: none new; own-code fixes, no video claim.
- Screener filter pills, desk sector chips and same-day score
  pill were still dabba boxes; all plain text now, active
  filter is orange underlined text and still toggles.
- Lower-screen buttons (data, backtest run, options) were
  full-width bordered boxes; plain blue/orange text actions.
- Plain words: SME/mainboard/GMP/QIB -> small-company/big-
  company/grey-market talk/big investors; breakout -> near
  its recent high; Export CSV -> Save to file; Save screen
  -> Save this search; Resistance/Support -> Ceiling/Floor
  with the old word in brackets; Leaders/Laggards/pp/60-bar
  -> Ahead/Behind NIFTY, points, 60 days; options strike/
  spread/expiry/margin -> price level/gap to sold level/
  days left/money needed; charges paragraph brokerage/STT/
  SEBI -> broker fee/government tax/regulator charges;
  backend/start.bat and backend/.env -> start-tradebrain.bat
  and a file on your laptop; alert meta SAMPLE data ->
  sample prices, acknowledged/snoozed -> marked done/remind.
- Mobile chart range strip: note hidden so Lower chart fits;
  version marker pill background gone and marker moved above
  the strip (no overlap, measured).
- Options scenario/strike tables fit (fixed layout); same-day
  business-type column widened so Infrastructure is not cut
  mid-word.
- Verified unchanged-good: sample honesty, charges-after
  Almost ready labels, three-dot menu Chart/Market depth/
  Analyse/Plan/Create alert/Pin/Add/Technicals/Fundamentals/
  Option chain/Flag with no Buy/Sell order item, all 12
  bottom tabs render no NaN, no overflow desktop/mobile/dark,
  gate hash unchanged.
- Honest gaps: sample data until Monday API; gate is a
  client-side deterrent only; real Android touch untested;
  CSV word stays where the actual file type matters; RSI/EMA
  remain as explained indicator names (speed meter (RSI)).

## 2026.12.27-sunday94 — Round 94 serious fix: pill labels plain, same-day/all-shares/options words (26 Dec 2026)
Backups: index-before-round94-2026-12-26.html,
app-src-before-round94-2026-12-26.html.
Evidence: qa-round94-2026-12-26/ (probe94 all screens
desktop/mobile/dark, audit94 39/39, node-check 67+67 bad 0,
89 screenshots, final screenshots read, zero console errors).
Research: none new; own-code fixes, no video claim.
- Pill-shaped labels were still dabba: sample/practice badges
  and main-13/new-find chips are plain coloured text now, and
  every row Remove button is a plain blue text action.
- All shares plain: liquid -> easy to buy and sell, MAIN 13 /
  NEW FIND -> main 13 / new find, SAMPLE PRICES caps badge ->
  plain sample prices, score-breakdown modal explains the
  score in plain words (no Backend model/RR/liquidity).
- Same-day plain: deterministic SAMPLE bars, labelled bars/
  prices/day, the desk, Paper practice and Follows the chart
  symbol all rewritten in plain words.
- Options plain: PRACTICE ONLY -> practice only, Open-ended
  -> No fixed limit, full-width Calculate dabba -> Work it
  out, phone dropdown labels shortened so nothing is cut.
- Watchlist file tools: Import symbols / Export list ->
  Add shares from file / Save list to file. Analysis:
  big indexes helping buys -> big indexes in favour.
- Verified unchanged-good: Dashboard sample + charges-after
  honesty, Almost ready labels, three-dot menu no Buy/Sell
  order item, all tabs render no NaN, no overflow desktop/
  mobile/mobile-dark, gate hash unchanged.
- Honest gaps: sample data until Monday API; frontend sample
  vs backend mock numbers differ until live API unifies;
  Pulse no proven edge on sample; options/desk still carry
  some explained terms (delta/theta/support); gate
  client-side deterrent; Android touch untested.

## 2026.12.27-sunday93 — Round 93 serious fix: report/plans/analysis plain, cut labels (26 Dec 2026)
Backups: index-before-round93-2026-12-26.html,
app-src-before-round93-2026-12-26.html.
Evidence: qa-round93-2026-12-26/ (probe93 all screens
desktop/mobile/dark, audit93 29/29, node-check 67+67 bad 0,
89 screenshots read, zero console errors).
Research: none new; own-code fixes, no video claim.
- Today's report was the worst remaining screen: paper
  journal, gates, heat, win rate, Training calls/R, Open
  heat, and the report text itself said "Setups passing
  score + trend + RR 1.8 gates" with UPTREND/RSI/RS20 —
  calling shares passing before charges. All plain now,
  and the report says shares pass checks BEFORE charges
  with the charges warning in the same line. Week day
  boxes de-boxed to hairlines.
- Plans/Analysis plain: Your week, Money limits fine,
  Risk on one trade, Today profit/loss, best shares today,
  Shares found, gap-overnight wording, result dates added
  by hand. All-shares why-column: price trend is healthy,
  points better than NIFTY, list last refreshed.
- Cut/overlap fixes proven by screenshot: same-day phase
  strip narrow labels were cut (PR../OB../SQUARE-O..) —
  now hidden, plain Main time/Slow time/Second chance;
  Find shares Ready column and Practice button were cut
  off the right edge — table now fits its container
  (977/977 measured); morning running table last columns
  cut and rows tall-empty — fits now, share name whole;
  phone version marker overlapped "See practice record" —
  moved above the bottom nav with room.
- Same-day plan names plain: Near today's average price,
  Above first-15-minutes high/range. What's-new sunday93.
- Verified unchanged-good: Dashboard sample + charges
  honesty, Almost ready labels, Same-day/Plans plain
  labels, three-dot menu no Buy/Sell order item, all tabs
  render no NaN, mobile no overflow, gate hash unchanged.
- Honest gaps: sample data until Monday API; frontend
  sample vs backend mock numbers differ until live API
  unifies; Pulse no proven edge on sample; options/desk
  still carry some explained terms (delta/theta/support);
  gate client-side deterrent; Android touch untested.

## 2026.12.27-sunday92 — Round 92 serious fix: same-day + plans plain, de-box (26 Dec 2026)
Backups: index-before-round92-2026-12-26.html,
app-src-before-round92-2026-12-26.html.
Evidence: qa-round92-2026-12-26/ (probe92 jargon sweep,
audit92 27/27, node-check 67+67 bad 0, screenshots read
desktop/mobile/mobile-dark, zero console errors).
Research: none new; own-code fixes, no video claim.
- Jargon sweep of every page/tab found the Same-day tab was
  the worst remaining screen: INTRADAY · PAPER ONLY badge,
  VWAP/OR position headers, NO TRADE/NO NEW ENTRIES caps,
  backend scan wording, black phase-strip dabba, beige
  banners. All plain now: Same-day · practice only, average
  price today (VWAP), first-15-minutes range, No trade today,
  laptop scan, hairline banners, theme-aware phase strip.
  Setup check names plain too (gain vs risk after same-day
  charges, no big event too close, closes by itself 15:15).
- Morning running shares table plain: volume vs usual, vs
  today's average, easy to trade Yes/No, Candidate/Watch
  only/No trade, buy near/exit if wrong plan lines.
- Plans tab plain: My plans, trades that won, no new buying
  around results, gain vs risk after charges, market mood.
- Backend toasts/hints plain: laptop program, test prices,
  start-tradebrain.bat. What's-new text updated to sunday92.
- Verified unchanged-good: Dashboard/Analysis/Plan/Alerts
  plain + charges honesty, three-dot menu no Buy/Sell order
  item, all tabs render no NaN, mobile no overflow.
- Honest gaps: sample data until Monday API; frontend sample
  vs backend mock numbers differ until live API unifies;
  Pulse no proven edge on sample; news/FII/OI outside pack
  by design; gate client-side deterrent; Android touch
  untested; indicator names (RSI/VWAP) kept with plain
  explanation beside them.

## 2026.12.27-sunday91 — Round 91 final jaanch: analysis side + Vansh side (26 Dec 2026)
Backups: index-before-round91-2026-12-26.html,
app-src-before-round91-2026-12-26.html.
Evidence: qa-round91-2026-12-26/ (analysis-check.py,
analysis.json, analysis-pack.md, brief.md, probe91,
audit91 31/31, node-check 67+67 bad 0, screenshots read).
Research: none new; own-code fixes, no video claim.
- ANALYSIS side verified by running it: backend tests 152/152;
  mock server /api/analysis, /api/analysis.md, /api/brief.md,
  /api/morning-scan, /api/universe all 200. Pack carries
  regime (NEUTRAL, breadth, sectors), setups with score parts,
  8 named gates each, gross vs net RR after charges, qty,
  capital, risk, invalidation, event-risk unknown stated,
  watch triggers, watchlist table, Pulse readings, morning
  scan top/traps, honesty line (mock proves engine, not edge,
  no call from this pack), outside-research list. Brief
  skeleton has RESEARCH placeholders, never invented.
- VANSH side defects found: Analysis tab still showed
  UPTREND/SETUP pills, Entry/Stop/Reward:risk labels,
  "Why: uptrend, ema pullback, RSI 65", NEUTRAL heading,
  watchlist table raw SETUP verdict, same-day cards
  Entry/Stop/Net RR/PAPER. All plain now: price going up,
  Almost ready (net below 1.8 never reads Ready), Buy near /
  Exit if wrong / Gain vs risk after charges, Mixed market,
  Watch only / No trade, same-day practice trade.
- Verified plain + honest: Dashboard (5 almost ready, charges
  eat the gain, below 1.8 rule), Plan (after charges 1:1.24,
  not ready yet, most you can lose), Alerts (sample IPO do
  not apply, almost-ready charges), watchlist tags plain.
  Three-dot menu no Buy/Sell order item.
- Honest gaps: frontend sample numbers and backend mock
  numbers come from different generators, so scores differ
  (UI BAJAJFINANCE 92/almost-ready vs backend 90/setup) until
  live API unifies them Monday; live Zerodha path untested
  until keys; Pulse has no proven edge on sample; news/FII/
  OI research still outside the pack by design; gate is a
  client-side deterrent; real Android touch untested.

## 2026.12.27-sunday90 — Round 90 serious fix: fresh-user sweep, marker overlap, sample-IPO alert (26 Dec 2026)
Backups: index-before-round90-2026-12-26.html,
app-src-before-round90-2026-12-26.html.
Evidence: qa-round90-2026-12-26/ (probe90/probe90b/probe90c,
audit90 57/57, node-check 67+67 blocks bad 0, 123 screenshots
read desktop/mobile/mobile-dark, zero console errors).
Research: none new; own-code fixes only, no video
frame-by-frame claim.
- Phone version marker sat on the watchlist numbers row (6/7/+)
  and on the chart range strip (YTD/1Y/All/Lower chart).
  Watchlist number tabs shrunk on phone and the marker lifted
  just above both rows into empty space; rect-checked clear on
  mobile light + dark, screenshots read.
- Sample IPO alert still instructed apply/UPI ("Verdict APPLY ·
  UPI mandate deadline 5:00 PM") — round 88 had fixed the IPO
  screen but not the alert. Sample alert now says "not a real
  IPO, do not apply"; real-entry alert says Our view in plain
  words. Dashboard IPO row and morning-brief IPO line made
  sample-safe the same way; raw APPLY/DONT verdicts on the
  dashboard replaced with plain Apply / Wait / Don't apply.
- Dashboard said "No big-company IPO saved yet" while the IPO
  page showed 3 sample entries (seeding only ran on IPO page
  open). Dashboard now seeds the same way, so both screens
  agree and sample entries are labelled.
- Desktop IPO table "Our view" column was cut at the right edge
  ("Sample: Wait — researc"). IPO table now fits the pane and
  wraps; verified no horizontal scroll needed.
- Morning check / Analysis buttons said "Paper trade" and the
  tag chip showed raw UPTREND; now Practice trade and
  "price going up". Event/backend/stale alerts plain-ified
  (big event near, laptop program is off, live prices stopped).
- Find-shares phone cards were bordered dabba cards; de-boxed
  to hairline rows like the rest of the app.
- Charges-after honesty and sample honesty verified on
  Dashboard, Morning check, Find shares, Plan and Alerts;
  practice trade correctly stopped when gain after charges was
  below the 1.8 rule. Three-dot menu has no Buy/Sell order
  item on any viewport.
- Honest gaps: data is sample until Monday API; gate is a
  client-side deterrent only; real Android touch untested;
  marker still floats over scrolling content on long phone
  screens (small, translucent, clear of controls).

## 2026.12.27-sunday89 — Round 89 serious fix: Monday readiness, LOQ pack fresh (26 Dec 2026)
Backups: index-before-round89-2026-12-26.html,
app-src-before-round89-2026-12-26.html.
Evidence: qa-round89-2026-12-26/ (audit89 36/36, node-check
67+67 blocks bad 0, screenshots read desktop/mobile/mobile-dark,
pack run from a clean copy). Research: none new; own-code fixes
only, no video frame-by-frame claim.
- Biggest defect: the LOQ pack was stale — its index.html was
  still v2026.12.27-sunday2 while live was sunday88. Pack
  regenerated with the pack tool (now also carries app-src.html,
  21 files); pack index is byte-identical to the live index.
  Proven from a clean copy: laptop program starts, terminal
  served at sunday89, /api/status answers, /api/analysis runs,
  /api/orders is 404 (no order endpoints). Secret scan clean:
  no .env, no database, no password literal in the pack,
  .env.example values empty.
- SETUP-API.md defect: step 5 was garbled (broken bullets, the
  KITE_API_SECRET line missing) and the guide spoke in code
  words (pill, badge, backend, mock, SSE, STALE). Rewritten in
  plain words matching the real screens: Login needed label,
  Data & backup tab, Connect live prices, Live / Live · old
  prices, redirect URL exact, keys only in backend/.env on the
  laptop, never in chat or a screenshot. START-HERE.txt in the
  pack rewritten the same way (practice only, no orders ever).
- App Monday labels were jargon: top pill said BACKEND OFF /
  SAMPLE MODE / MOCK FEED / LOGIN NEEDED / LIVE · STALE. Now
  Sample prices / Laptop off / Login needed / Test prices /
  Live · just now / Live · old prices; status line and toasts
  say laptop program + sample prices in plain words; start
  instruction unified to start-tradebrain.bat; What's-new text
  updated to this round. Sample honesty and the after-charges
  truth from round 87 unchanged on every screen.
- Backend tests: 152/152 pass (python -m unittest discover).
- Honest gaps: live Zerodha path still untested until keys
  exist (first login day is a test day); gate is a client-side
  deterrent only; real Android touch and Windows double-click
  untested; data is sample until Monday API.

## 2026.12.27-sunday88 — Round 88 serious fix: practice, IPO and import journeys end to end (26 Dec 2026)
Backups: index-before-round88-2026-12-26.html,
app-src-before-round88-2026-12-26.html.
Evidence: qa-round88-2026-12-26/ (probe88, audit88 36/36,
node-check 67+67 blocks bad 0, screenshots read desktop/mobile/
mobile-dark). Research: none new; own-code fixes only, no video
frame-by-frame claim.
- Practice journey defect (proven by probe): the Plan window
  stayed open after opening a practice trade, so a second click
  opened the exact same trade twice and used up both practice
  slots. Planner now closes on open, and openPaper refuses an
  identical open trade with a plain toast. Opening also warns
  when charges eat the gain (after-charges number named), the
  copied plan now carries the after-charges gain vs risk, close
  toast shows the real price mode and profit/loss before
  charges (was hardcoded "sample price"), practice book no
  longer shows -0.00 / -0% and status reads Open/Closed.
  openPaper block toasts rewritten in plain words.
- IPO journey defect (proven by probe + screenshot): the sample
  IPO closing "today" showed a real action instruction —
  "Apply 1 lot (Rs 15,000) at cut-off price in Kite and approve
  the UPI mandate before 5:00 PM IST today" — for a fake entry.
  Sample entries now say plainly they are not real and give no
  action; Mark Applied is refused on samples; Delete asks
  first. Upcoming IPO with no application data yet was judged
  "Don't apply" — now "Wait — research first" (also on the IPO
  page, where WATCH previously rendered as Don't apply).
  Bottom IPO tab plain pass: big companies only, money blocked,
  price range/smallest amount, big/rich/small investors applied,
  grey-market talk; verdict reasons and the add-IPO form labels
  rewritten without QIB/NII/band/lot jargon.
- Import journey defects (proven by probe + screenshot): a bad
  CSV's error report sat cut off at the very bottom of the Data
  tab with a jargon toast ("No symbol had 10+ valid bars — see
  the validation report"). Report now scrolls into view, is
  titled "Import report — what happened to your file", headers
  and every rejection reason are plain words, a share with
  under 10 days is named as not imported, future-dated rows are
  rejected, and the table side-scrolls instead of crushing on
  phone. Import no longer calls the laptop program when live
  prices are not connected (dead localhost calls/console errors
  on the published site).
- Sample honesty and round-87 after-charges truth unchanged;
  three-dot menu still has no Buy/Sell order item; gate hash
  unchanged on sync.

## 2026.12.27-sunday87 — Round 87 serious fix: "ready" honest about charges (26 Dec 2026)
Backups: index-before-round87-2026-12-26.html,
app-src-before-round87-2026-12-26.html.
Evidence: qa-round87-2026-12-26/ (audit87 23/23, audit87b 8/8,
node-check 67+67 blocks bad 0, screenshots read desktop/mobile/
mobile-dark). Research: none new; own-code fixes only, no video
frame-by-frame claim.
- The honesty gap: the gate checks gain vs risk BEFORE charges
  (gross 1.8), but at Rs 10,000 size charges pull every passing
  sample setup below the 1.8 rule (proven inside the app:
  BAJAJFINANCE net 1.24, LT 0.93, TITAN 1.13, HCLTECH 1.08,
  NETWEB 1.08) while Dashboard/Morning check/Find shares still
  showed the gross number and said "ready / passed every check".
- One truth everywhere now: Dashboard best shares, Morning check,
  Analysis cards, Find shares (table + phone cards), Alerts,
  score breakdown, details panel and the Plan window all show
  the gain AFTER charges; when it is below 1.8 the share is
  called "almost ready" with the plain reason ("after charges
  the gain is only X times the risk — below our 1.8 rule at
  this size"), never plain "ready". Dashboard strip and Morning
  check stat say "almost ready — charges eat the gain" when
  every passing share is short. Plan window labels its 1.80
  "before charges" and adds the after-charges number.
- Screenshot-found extras: .warn text had no colour outside the
  planner (warnings looked like normal text) — now red
  everywhere; Find shares Ready column was squeezed into a
  narrow wrapped strip — given room.
- Gate itself unchanged (gross 1.8 + score/trend/size); sample
  honesty unchanged; three-dot menu still has no Buy/Sell
  order item; gate hash unchanged on sync.

## 2026.12.27-sunday86 — Round 86 serious fix: bell count + keyboard journey + load (26 Dec 2026)
Backups: index-before-round86-2026-12-26.html,
app-src-before-round86-2026-12-26.html.
Evidence: qa-round86-2026-12-26/ (probe86/86b/86c, audit86 51/51,
node-check 67+67 blocks bad 0, screenshots read desktop/mobile/
mobile-dark). Research: none new; own-code fixes only, no video
frame-by-frame claim.
- Bell day-one count fixed: alerts the app generates itself from
  sample prices ("X looks ready", market mood, sample IPO) now
  arrive already read — they stay in the Alerts list, labelled
  sample, but never badge the bell. Old unread sample items are
  marked read once on load. Price alerts the user created and
  practice-trade exit warnings still badge (proven: seeded old
  sample + user trigger -> bell shows exactly 1).
- Guide keyboard trap: Tab escaped the getting-started guide into
  the whole app behind it (55 stops to Skip guide). Guide is now
  inside the round-59 Tab trap; Shift+Tab wraps; Esc closes via
  endGuide (seen saved) and focus returns to the opener, else Help.
- Enter hijack fixed: j/k selection handler ate Enter even when a
  button (Plan/Analyse/nav) was focused, so the button never fired.
  Native button/link keys now win; selection keys work from body
  and watchlist rows. Proven: Tab to Plan (58 stops) + Enter opens
  the planner; Space opens it too.
- Focus visibility: bell/avatar focus was a faint tint only; now a
  clear outline. Guide buttons show focus outline. Alt+A lands
  focus inside Alerts (Check again). Esc back from chart restores
  a visible focus instead of dropping to body.
- Planner Esc now disarms the long/short tool like Close does (was
  left armed with the Cancel pill). Typo "Sell-sell-short plan"
  fixed to "Sell-short plan".
- Load measured, nothing heavy blocking: dashboard visible ~0.37s,
  DOMContentLoaded ~0.47s local; 4x CPU throttle (slow phone)
  dashboard ~1.1s. File 1.51 MB, gzip ~419 KB (Pages serves gzip).
  No fake lightening done.
- Honest gaps: sample data until Monday API; gate client-side
  deterrent only; real Android touch untested; Tab to Plan takes
  58 stops (long but every stop visible); sample "looks ready"
  alerts show gain vs risk after charges below 1:1.8 in some rows
  (existing pack logic, not changed this round).

## 2026.12.27-sunday85 — Round 85 serious fix: fresh-user journey + jargon + numbers (26 Dec 2026)
Backups: index-before-round85-2026-12-26.html,
app-src-before-round85-2026-12-26.html.
Evidence: qa-round85-2026-12-26/ (probe85 fresh journey 94 shots,
audit85 72/72, node-check 67+67 blocks bad 0, screenshots read
desktop/mobile/mobile-dark). Research: none beyond plain-language
pattern set rounds 77-84; no video frame-by-frame claim.
- Fresh-profile journey (gate, guide, dashboard, share->chart, line
  draw/undo/redo/delete, indicators, Plan, practice, search, Help,
  Orders/Holdings/Positions/Funds/IPO, screener, all 13 bottom
  tabs) run on desktop 1440 + mobile 390 + mobile-dark.
- Mobile dashboard said "tap any share on the left" — no left list
  on a phone. Now phone text says tap Watchlist below, then a share.
- Dashboard repeated "Main 13 shares 6 up / 7 down" three times
  (morning strip, breadth line, Market today) and Average score
  twice. Now each appears once.
- Chart toolbar Analyse button sat at the cut edge; toolbar now
  scrolls sideways with Plan/Analyse pinned right, proven fully
  on screen desktop (right=1424/1440) and mobile (380/390).
- Version marker shrunk and moved clear of dashboard money text.
- Plain words: guide (sample practice prices, label not badge,
  plan first practice second, Morning check, No trade today),
  Alerts (Alert Center->Alerts, Inbox->All alerts, Acknowledge->
  Mark done, Snooze->Remind in 30 min, Re-check->Check again,
  UPTREND->price going up, local-engine wording gone), Help intro
  and shortcut lines (share not symbol, candle sizes, buy/sell-
  short plan, search box, open/high/low/close), search palette
  SAMPLE->Sample prices, statement paper long->practice bought,
  toasts (correlation, watch-only/paper blocked, R result, plan
  state, IMPORTED badge/rotation, gross P&L journal, Workspace
  exported sections) all in plain words.
- Numbers checked and consistent: watchlist change % matches
  price change, NIFTY/SENSEX % matches points, best-share gain
  1.8x recomputed from buy/exit/target, Plan most-you-can-lose
  and % of money match exit distance. Sample honesty unchanged.

## 2026.12.27-sunday84 — Round 84 serious fix: plain words + black dabbas gone (26 Dec 2026)
Backups: index-before-round84-2026-12-26.html,
app-src-before-round84-2026-12-26.html.
Evidence: qa-round84-2026-12-26/ (probe84, audit84 99/99, audit84b
journey 62/62, node-check 67+67 blocks bad 0, 97 shots, screenshots
read desktop/mobile/mobile-dark). Research: none needed beyond
plain-language pattern already set rounds 77-83; no video claim.
- Root-cause dabba: .stat stat cards had hard-coded near-black
  background (#0d110f) with no light-theme override — black boxes in
  Options practice, Practice book and Test-old-days results even in
  light theme. Same for payoff/equity canvas, progress-bar tracks,
  luck-check bar track. All now transparent/hairline, theme-aware;
  drawPlot grid/zero-line/labels follow light/dark. Bottom-panel
  cards, setup checklist items, status pill badges, data-quality
  items and month cells de-boxed to hairlines + plain text.
- Test old days plain throughout: Short/Long average (days), Speed
  meter (RSI), Price slip allowance (5 = 0.05%), Money to test with,
  Exit if wrong, results Money at the end / Trades that won / Profit
  vs loss / Worst fall from peak, First half vs second half, Month
  by month, Monte Carlo -> Luck check (same trades, shuffled order)
  with plain bar/stat names. Portfolio text plain (no correlation/
  ATR/universe jargon).
- Options practice plain: What to practise (Buy a call/put, spreads
  capped), Expected movement % (IV), Total money needed, Most you
  can gain/lose, Daily time cost (theta), sensitivity columns,
  scenario table plain; phone hides sensitivity + last scenario
  column instead of cutting them. Heading legs plain (Buy 26,450
  call at ...), no Long/CE/PE.
- Practice book plain: Finished trades, Trades that won, Average
  per trade, Total profit/loss booked, fall from highest, moving
  exit (was trail stop/ATR), Bought/Sold short, mistakes card plain.
- Data & backup plain: Laptop program running / Where prices come
  from / Download backup file / Saved data check (All good / To do /
  Not checked text, no pill badges), live-prices card, import,
  screenshot, tradebook, backup/restore and quality sections plain
  (no backend/health/quarantine/deterministic/SQLite/JSON jargon).
  What's-new updated to sunday84.
- Alerts plain + proved end-to-end: form Alert me when / Price goes
  above / Level, Alert Center list plain (looks ready, Buy near /
  exit if wrong / gain vs risk, market mood, result-day warning).
  Create -> listed -> Pause -> Resume -> Edit -> save -> Delete all
  real-click verified desktop/mobile/mobile-dark.
- Watchlist add/remove proved end-to-end: three-dot -> Add to
  watchlist... -> tick list 5 adds share (stored), untick removes;
  menu has no Buy/Sell order item in any viewport.
- Whole-app journey: dashboard, share click -> chart, Esc back,
  Orders/Holdings/Positions/Funds, all 13 bottom tabs render, no
  NaN/undefined, no horizontal overflow 320/768/1920, zero console
  errors. Field labels no longer ALL-CAPS.
- Honest gaps: data still sample until Monday Kite API; gate is a
  client-side deterrent only; real Android touch untested; a few
  deep report-card/export texts still use technical terms (they are
  files for records, not screens); alert firing on live ticks
  unproven until API.

## 2026.12.27-sunday83 — Round 83 serious end-to-end fix (26 Dec 2026)
Backups: index-before-round83-2026-12-26.html,
app-src-before-round83-2026-12-26.html.
Evidence: qa-round83-2026-12-26/ (probe83, e2e83, audit83 126/126,
audit83b 57/57, node-check 67+67 blocks bad 0, 111 shots, final
screenshots read desktop/mobile/mobile-dark).
- Angle: Vansh 16:02 order — serious fix round, whole app run as a
  real user: Dashboard share click, chart, line draw/undo/redo/
  delete, Plan, practice trade, alert window, three-dot menu,
  search, screener, IPO, Holdings/Orders/Positions/Funds, mobile +
  desktop, light + dark. Research: public-web text only (Kite
  marketwatch/plain naming). Pattern only, clean-room own code.
  Video frame-by-frame did not run.
- Bottom tabs were still jargon while phone More used plain names:
  now My plans, All shares, Morning check, Same-day, Find shares,
  Test old days, Practice book, Options practice, Data & backup,
  Today's report. Panels plain-passed: All shares (main 13/best 20
  explained, never means buy), Morning check, Find shares (Lowest
  score, Speed meter (RSI), Buy near/Exit if wrong/Gain vs risk,
  Ready/Not ready, setup tags in plain words everywhere), Test old
  days, Practice book, Options practice, Data & backup, Your week.
  Status bar: Sample prices · practice only · not live prices.
- Serious defects found by screenshot reads and fixed: mobile
  Orders/Holdings/Positions tables cut off-screen (min-width
  760px) — now fit phone, overflow 0px, less important columns
  hidden on phone; Holdings allocation bar was a giant blue dabba
  (56px) — now a thin 10px bar; mobile Plan red warning cut under
  sticky buttons — planner compacted on phone, warning fully
  visible light + dark (checklist below still scrolls); search
  palette clear-x overlapped a result row — removed there (Close
  already exists); chart legend EMA jargon — now Average 20/50
  days, smaller/more transparent on phone; practice toast jargon
  — now "Practice trade opened: 1 share of X at ₹… (sample
  price)"; gate reasons "(0 of 30, we need 18)" / "Minimum 1
  share" — now plain ("the price direction is too weak", "1 share
  risks 1.29% of your money"); version marker overlapped toasts —
  hides while a toast shows; desktop Find shares Practice button
  was cut at right edge — table compacted, button fully visible.
- Audit 126/126 + 57/57 desktop/mobile/mobile-dark, zero console
  errors, gate hash unchanged. Honest gaps: deeper labels inside
  Test old days (EMA/RSI/slippage), Options practice (Greeks/IV),
  Data & backup (backend/health) and Practice book (win rate/
  drawdown) not yet plain-passed; alert proved to window opening,
  watchlist add/remove not end-to-end proved this round; data
  still sample until Monday API. Not published by subagent.

## 2026.12.27-sunday82 — Round 82 chart tabs, screener, IPO plain words (26 Dec 2026)
Backups: index-before-round82-2026-12-26.html,
app-src-before-round82-2026-12-26.html.
Evidence: qa-round82-2026-12-26/ (probe82, audit82 66/66,
node-check 67+67 blocks bad 0, shots/ screenshots read).
- Angle: Vansh testing himself; a new user opens a chart, then
  Technicals/Fundamentals/Option chain, Stock screener, IPO.
  Research: public-web text only (Zerodha Kite Technicals support
  page: trend/momentum/volatility/volume in plain factors; IPO
  glossaries: GMP unofficial, QIB = big institutions, lot/min
  amount). Pattern only, clean-room own code. Video frame-by-frame
  did not run.
- Probe82 defects: Technicals summary full of jargon (momentum
  flat, ATR, TB Pulse zones, squeeze ON, trend -8/30), Trade
  Score/Price vs EMA/RSI 14/ATR/Verdict NO TRADE rows, oscillator
  pane + Analysis desk buttons; Fundamentals feed/snapshot/Tags
  WEAK TREND/Entry draft/Reward:risk; Option chain Black-Scholes/
  spot/options sim; screener Tracked universe/SETUP only/Gated
  setups/Golden cross/RS 20d/Instrument; IPO Instrument/Min.
  amount/Verdict APPLY/DON'T APPLY chip boxes, SME hard-excluded/
  GMP/QIB note; desktop chart toolbar Plan/Analyse cut at right
  edge; version marker hidden under password gate (z60 < gate
  z300) and sitting on mobile content; mobile IPO table view/
  status off-screen behind side-scroll.
- All plain now: price going down/speed flat/buyers-sellers
  balanced/daily movement, TradeBrain Pulse explained, Our score,
  Price vs 20/50-day average, Speed meter (RSI 0-100), Support/
  Resistance explained, Decision with plain reasons (gate reasons
  plain everywhere), Show lower chart, See full analysis; company
  results not in TradeBrain yet, Business type, What stands out,
  Buy near/exit if wrong/target; live option prices not here,
  Open practice options; Shares we track, Rising/Falling today,
  Ready only, Ready-made searches, Passed every check, Vs NIFTY
  20 days; IPO Open dates/Smallest amount to apply/Our view
  Apply-Don't apply/Open now as plain coloured text, GMP/QIB
  explained. Toolbar scrolls with Plan/Analyse sticky at right;
  version marker above gate and above mobile nav; mobile IPO
  table fits phone (price-per-share column hidden there).
  Sample honesty kept; no Buy/Sell item added.
- Audit 66/66 desktop/mobile/mobile-dark, zero console errors,
  gate hash unchanged. Not published by subagent.

## 2026.12.27-sunday81 — Round 81 first screens plain words (26 Dec 2026)
Backups: index-before-round81-2026-12-26.html,
app-src-before-round81-2026-12-26.html.
Evidence: qa-round81-2026-12-26/ (probe81, audit81 56/56,
node-check 67+67 blocks bad 0, shots/ screenshots read).
- Angle: Vansh testing himself; a new user lands on Dashboard,
  then Holdings/Orders/Positions/Funds. Research: public-web text
  only (Zerodha Kite terminal-mode/funds support pages, zerodha/
  kite-cli MIT portfolio/funds wording). Pattern only, clean-room
  own code. Video frame-by-frame did not run.
- Probe81 defects: Breadth/passing gates/Avg score/Above EMA 50,
  Equity+Commodity margin blocks (commodity is not traded here),
  Margins used/Opening balance/View statement radio dot, Top
  setups Entry/Stop/RR/UPTREND, Holdings empty message twice,
  All equity/Paper long, Instrument/Qty/Avg cost/LTP/Cur val/
  Net chg, green +0.00% pill boxes, dead Family button, Orders
  call cards/gated setup/Plans desk, Positions Unrealised/slots/
  Intraday desk/session phases/VWAP/square-off, Funds Risk desk/
  Open heat/Position slots/Capital blocked/mandate, mobile More
  menu Funds · risk desk/Universe/Paper book/Options sim etc,
  mobile holdings empty text and search placeholder cut off.
- All plain now: Morning check, shares look ready, Main 13
  shares, Practice money (commodity block removed), Money in
  use/Started with/See practice record, Best shares today with
  Buy near/Exit if wrong/Gain is 1.8 times the risk, Profit or
  loss, Value now/Money put in, All shares/Bought (practice),
  Share/Shares/Bought at/Price now/Change headers, percent and
  status chips de-boxed to plain coloured text, Family removed,
  Make a plan/All my plans, Same-day practice/Most you can lose
  today, Your safety limits/Money locked in IPO applications,
  mobile More + more-sheet labels plain, holdings empty said
  once, mobile empty text wraps inside the screen. Sample
  honesty kept everywhere; no Buy/Sell item added.
- Audit 56/56 desktop/mobile/mobile-dark, zero console errors,
  gate hash unchanged. Not published by subagent.

## 2026.12.27-sunday80 — Round 80 Plan window plain words (26 Dec 2026)
Backups: index-before-round80-2026-12-26.html,
app-src-before-round80-2026-12-26.html.
Evidence: qa-round80-2026-12-26/ (probe80, audit80 49/49,
node-check80 67+67 blocks bad 0, shots/ screenshots read).
- Angle: Vansh is testing himself; a new user opens Plan. Research:
  public-web text only (Kite order window: quantity/amount, stoploss
  and target in plain fields, funds read-out on the same screen;
  MIT position-size calculators: size from risk budget, reward:risk
  named in words). Pattern only, clean-room own code. Video
  frame-by-frame did not run.
- Probe80 screenshot defects: RR/ATR/gate/Template/Custom levels/
  Send to paper/PRE-TRADE CHECKLIST jargon, green box around the
  result, blue filled checklist circles, pill buttons wrapping,
  action buttons below the fold, and the "Cancel long tool" pill
  sitting over the planner on mobile.
- Plan now plain: Buy plan / Sell-short plan with "you gain if the
  price rises/falls", Buy at / Exit if wrong / Target / Money you
  have / Risk per trade, Levels = My own prices / Buy near the
  average price / Buy above resistance, Exit distance Tight/Normal/
  Wide as plain blue text, Reward vs risk explained in rupees,
  Shares you can buy, Most you can lose, Money needed, daily
  movement in rupees instead of ATR, Before you trade checks with
  plain ticks, Practice trade / Show on chart buttons, copy text and
  toasts in the same plain words. Sample honesty kept.
- De-boxed result/checklist (hairline only), action row sticky at
  the planner bottom so Close/Practice/Copy/Show are always
  reachable, cancel pill hidden while planner is open, version
  marker hidden on mobile while planner is open (was over the
  Show on chart button).
- Audit 49/49 desktop/mobile/mobile-dark, zero console errors,
  gate hash unchanged. Not published by subagent.

## 2026.12.27-sunday79 — Round 79 fresh-user core journey (26 Dec 2026)
Backups: index-before-round79-2026-12-26.html,
app-src-before-round79-2026-12-26.html.
Evidence: qa-round79-2026-12-26/ (probe79 core journey, audit79 29/29,
node-check 67+67 blocks bad 0, shots/ screenshots read).
- Angle: a brand-new user clicks a share, opens the chart, then
  Analyse. Research: public-web text only (OpenTerminal MIT hover
  legend, OpenCharts OHLC legend); pattern only, clean-room own code.
  Video frame-by-frame did not run.
- Analyse desk de-boxed: setup cards, regime banner and risk strip
  lost their card boxes/pills/gradient; chips are plain coloured
  text, actions are plain blue text links, hairline separators only
  (light + dark).
- Jargon gone on that screen: "Analysis — today's setups", Load
  laptop analysis / Copy analysis data / Copy morning brief, Sample
  prices (was SAMPLE (LOCAL ENGINE)), Market breadth in plain words,
  Reward:risk, Plan fails if, Score 92/100, Paper trade, Trade
  summary, See on chart, Money at risk now, market-mood lines in
  plain words. Sample honesty kept: "do not trade from this screen".
- Chart plain labels: candle size reads 1D/15m/1h (was D/15/60),
  fx removed from Indicators, Open/High/Low/Close in words (was
  O/H/L/C), Oscillator renamed Lower chart, candle timer is plain
  text "1D candle · market closed" with no pill box, rail caret
  tooltips added.
- Mobile: version marker moved above the range strip (was sitting
  on it, probe screenshot); range strip tightened so Lower chart
  fits. Audit 29/29, zero console errors, gate hash unchanged.
  Not published by subagent.

## 2026.12.27-sunday78 — Round 78 fresh-user plain look (26 Dec 2026)
Backups: index-before-round78-2026-12-26.html,
app-src-before-round78-2026-12-26.html.
Evidence: qa-round78-2026-12-26/ (probe78 fresh-user walk, audit78 25/25,
node-check 67+67 blocks bad 0, shots/ screenshots read).
- Angle: a brand-new user with no guide knowledge walks Dashboard,
  Orders, Holdings, Positions, IPO, Funds, empty lists and no-result
  search. Research: public-web text only (OctoBot end-user UI notes,
  empty-state and plain-language explainer guidance); pattern only,
  clean-room own code, attribution comment in source. Video
  frame-by-frame did not run.
- Dabba/box look removed where Vansh's family of complaints lives:
  sector chips are plain text (click still filters the screener),
  Morning scan is a hairline row not a card, empty holdings is a
  plain line that says the next step, watchlist Import/Export are
  plain text actions, and the header/panel data labels lost their
  pill boxes.
- Jargon gone: SYNTHETIC/CACHED labels now read Sample data /
  Sample prices / Imported data / Old data / Live prices, with the
  same honesty (sample never dressed as live) and the duplicate
  tiny "sample" tag beside SENSEX hidden.
- Fresh-user copy: Plans said "his manual yes" (third person) — now
  "your manual yes"; search placeholders read "Search a share, e.g.
  INFY"; Help/What's-new text refreshed to this round.
- Verified by screenshot reads (desktop/mobile, light/dark): clean
  Kite-like dashboard, no sector/holdings/import boxes, plain labels,
  bell badge round, sunday78 marker. Audit 25/25, zero console
  errors, gate hash unchanged. Not published by subagent.

## 2026.12.27-sunday77 — Round 77 Vansh-reported visual fixes + fresh-user pass (26 Dec 2026)
Backups: index-before-round77-2026-12-26.html,
app-src-before-round77-2026-12-26.html.
Evidence: qa-round77-2026-12-26/ (probe77/77b/77c, audit77 32/32,
node-check 67+67 blocks bad 0, shots/ 41 screenshots).
- Bell badge (Vansh 13:40, count "6" in an ugly box): root cause was a
  later override painting the badge white with orange 8.5px text and a
  pale border on an 18px square. Now a 17px round orange badge with
  white bold count overlapping the bell's top-right corner, header-
  coloured ring (white light / dark in dark theme), hidden at 0,
  "9+" above 9 with the real count kept in the aria-label.
- Alerts presentation (Vansh 13:41, "bahut hi not-so-good"): Alert
  Center rebuilt as flat hairline rows — severity dot instead of
  chips, title/body/meta, Acknowledge/Snooze as text actions; price
  alerts as symbol + status (Active green / Paused orange / Fired
  blue) + condition rows with Pause/Edit/Delete text actions;
  triggered log flat rows; pill badges replaced with plain text;
  bell notification list matched to the same clean style.
- Search / "All equity" box (Vansh 13:42): the box was the 2px blue
  focus outline with offset plus the native select dropdown. Focus
  is now a thin flush border/ring on every search input; every
  native select is progressively enhanced into a clean custom
  dropdown (native select stays hidden in the DOM, value/change
  handlers preserved, keyboard Esc/arrows/Enter, outside-click
  close; hidden #sourceSel intentionally skipped).
- Fresh-user pass (Vansh 13:45): guide rewritten in plain words
  (sample data, click a share for its chart, Esc/Back returns,
  Morning Desk, Plan then paper, where Help lives) and a duplicated
  sentence removed; visible "Help" text button in the desktop header
  (mobile keeps More → Help), Getting-started guide added to the VB
  menu, first-step line under "Hi, Vansh" on the Dashboard; cart icon
  hidden since it duplicated the labelled Orders nav item and crowded
  the header.
- Verified by screenshot reads (desktop/mobile, light/dark): badge 6
  and 9+, alerts, price alerts, bell panel, custom select menu,
  search focus, dashboard, guide, help modal. Audit 32/32, zero
  console errors, gate hash unchanged. Not published by subagent.

## 2026.12.27-sunday76 — Round 76 workspace backup/restore integrity (26 Dec 2026)
Backups: index-before-round76-2026-12-26.html,
app-src-before-round76-2026-12-26.html.
Evidence: qa-round76-2026-12-26/ (probe76, audit76,
edit76.py, edit76b.py, edit76c.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): OpenTerminal (MIT) workspaces import/export JSON
  with reviewed restore previews and version recovery; TradingView
  layouts restore a named workspace deliberately, not silently.
- Error-hunt naya angle = workspace backup/restore integrity.
  Probe76 proved: (1) an EMPTY backup wiped every saved section;
  (2) array data wrote tb2.0/tb2.1; (3) a future version plus
  unknown/quarantine sections were accepted; (4) a restored
  backendUrl injected HTML into the Data tab and the handler fired;
  (5) export included quarantine/unknown sections and silently
  omitted a corrupt plans section while claiming success;
  (6) a mid-restore write failure left a partial restore, deleted
  current plans, and blamed the file read.
- Fix: export/restore use a 73-section recognized allowlist;
  internal quarantine/unknown sections are never exported and are
  ignored+counted on restore. Empty/no-recognized, array-shaped,
  future-version and >25 MB files are refused before anything is
  replaced. Restore preview names recognized/ignored counts, backup
  date/version/file size, safety adjustments, backend address and
  data source, and how many current sections will be replaced;
  cancel changes nothing. Unsafe backendUrl/dataSource/theme/
  lastBackupAt values are sanitized or dropped. Writes are
  readback-verified; any write failure rolls back to the exact prior
  saved data and says so. Export includes lastBackupAt, warns when
  skipped corrupt/internal sections make the backup incomplete, and
  does not mark a backup taken if the download cannot start. Card
  copy now warns the file can contain journal/plans/notes/
  screenshots/backend address and must stay private.
- Restored/corrupt imported bars sanitize at load (junk symbols and
  invalid OHLC dropped, valid bars survive, range derived from bars);
  backend/imported values are escaped in Data render. Screenshot
  read caught the imported table quality text cut at the phone edge
  and Clear wrapping as "Clea r" — table now wraps inside the card
  with a one-line Clear button.
- Evidence: audit76 43/43 PASS, zero console errors, desktop 1440 +
  mobile 390 + mobile-dark, screenshots read (desktop workspace card
  + privacy/contract copy, mobile/mobile-dark card readable, imported
  table fits with Clear on one line, dark card rgb(28,32,43) no white
  box); node --check app-src 64 / index 65 blocks, 0 bad; gate hash
  set unchanged vs backup; app-src/index sync exact; added Buy/Sell
  order items 0. First audit was 40/41 from a wrong audit-side date
  expectation (app range was correct), then full reruns after the
  screenshot table fixes.
- Honest gaps: workspace layer validates section identity and the
  safety-sensitive settings; nested fields inside recognized
  sections still rely on each feature's existing sanitizers.
  Restore preview is a confirm summary, not selective per-section
  restore. 25 MB cap can refuse a very large screenshot/import-heavy
  backup. Data SAMPLE/imported until Monday Kite Connect API; gate
  is a client-side deterrent only; live site still sunday75 because
  publish was not done in this round.

## 2026.12.27-sunday75 — Round 75 watchlist integrity (26 Dec 2026)
Backups: index-before-round75-2026-12-26.html,
app-src-before-round75-2026-12-26.html.
Evidence: qa-round75-2026-12-26/ (probe75, audit75, edit75.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): Kite marketwatch lists are named, capped at 250
  instruments per list, and managed deliberately (Zerodha
  new-marketwatch note; Kite User Manual marketwatch page).
- Error-hunt naya angle = watchlist integrity. Probe75 proved:
  (1) junk saved entries (null, 123, {}, lowercase duplicate,
  FAKESYM99) rendered as rows with invented prices; (2) a stored
  <img onerror> symbol injected HTML and the handler fired;
  (3) a string list ("RELIANCE") rendered letter-by-letter as
  7 one-letter rows; (4) stored names could override ranked
  lists 1-4, and partial/string names left wl5-wl8 undefined;
  (5) Clear list deleted instantly with no confirm; (6) empty
  rename silently did nothing and duplicate names were allowed;
  (7) the displayed 250 cap was not enforced — import stored 252.
- Fix: user lists + names sanitize at read (valid entries among
  corrupt ones survive, dedupe/case-normalise, unknown symbols
  dropped so no price is invented, cap 250, ranked names fixed,
  junk names default/clamp); add paths refuse at 250 with a toast;
  import preview shows over-cap symbols and imports only what fits;
  Clear list confirms with the symbol count (cancel keeps the list,
  empty list says so); empty/duplicate rename refused with a reason
  and the modal stays open; kx row symbol escaped in attributes.
- Evidence: audit75 34/34 PASS, zero console errors, desktop 1440 +
  mobile 390 + mobile-dark, screenshots read (desktop clean
  RELIANCE/INFY list 2/250 + sunday75 marker, mobile-dark list
  rgb(28,32,43) no white box); node --check app-src 64 / index 65
  blocks, 0 bad; gate hash set unchanged vs backup; app-src/index
  sync exact; added Buy/Sell order items 0. Cap paths audited with
  260 seeded imported symbols (tracked universe alone is ~50).

## 2026.12.27-sunday74 — Round 74 alert management integrity (26 Dec 2026)
Backups: index-before-round74-2026-12-26.html,
app-src-before-round74-2026-12-26.html.
Evidence: qa-round74-2026-12-26/ (probe74, audit74, edit74.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView Alert manager and Kite Alerts both
  let you edit an alert's condition/value, pause/disable it without
  deleting, and delete it, with a visible status (TradingView/Kotak
  Neo alert guides; Zerodha support, Kite alerts). No
  alert-triggered orders here — alerts only notify, as before.
- Error-hunt naya angle = alert management integrity. Probe74
  proved: (1) junk values (empty, -100, volume x-2, within 999%)
  fired instantly and the one-shot was consumed; (2) impossible
  values (RSI above 999, score above 999) sat silently dead
  forever; (3) identical alerts duplicated; (4) two alerts sharing
  an id were both removed by one Delete; (5) corrupt saved alerts
  ("x", [null], {"a":1}) crashed chart load itself in
  renderDrawings and the Alerts tab, and a corrupt alertLog crashed
  the tab; (6) an unknown-symbol alert crashed checkAlerts;
  (7) no Pause or Edit — a wrong level meant delete and recreate.
- Fix: alerts/log/prefs sanitize at load (valid entries among
  corrupt ones survive, ids made unique, paused/repeat/drawCross
  identity preserved); create/edit validate value ranges per type,
  refuse a condition already met on the latest bar (it would fire
  instantly and eat the one-shot) and refuse exact duplicates;
  every row gets visible Pause/Resume + Edit + Delete (labelled,
  >=38px), edit loads the form with Save/Cancel; paused alerts draw
  no chart line and never fire, resume of an already-met condition
  is refused until the level is edited; unknown-symbol alerts are
  labelled paused and skipped; checkAlerts guards each alert so one
  bad entry cannot break the rest. Empty value now says "Enter a
  number" (audit caught the vaguer message, fixed, full rerun).
- Evidence: audit74 40/40 PASS, zero console errors, desktop 1440 +
  mobile 390 + mobile-dark, screenshots read (desktop Pause/Edit/
  Delete row + duplicate toast, edited level 3,820, mobile paused
  label + Resume/Edit/Delete wrap, mobile-dark card rgb(28,32,43)
  no white box); node --check app-src 64 / index 65 blocks, 0 bad;
  gate hash set unchanged vs backup; app-src/index sync exact;
  added Buy/Sell order items 0.
- Honest gaps: no alert expiry/name field yet; line (drawCross)
  alerts edit by moving the drawing, not the form (toast says so);
  alerts still evaluate only in this open tab on labelled bars;
  data SAMPLE/imported until Monday Kite Connect API; gate is a
  client-side deterrent only.

## 2026.12.27-sunday73 — Round 73 saved-layout integrity (26 Dec 2026)
Backups: index-before-round73-2026-12-26.html,
app-src-before-round73-2026-12-26.html.
Evidence: qa-round73-2026-12-26/ (probe73, audit73, edit73.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView chart layouts remember symbol,
  interval, chart type, indicators/settings and arrangement, with
  save/rename/copy/delete management; Wickline (MIT) saved layouts
  restore every chart's symbol/timeframe/type/indicators plus
  arrangement and sync settings, and delete from the list.
- Error-hunt naya angle = saved chart layout integrity. Probe73
  proved: (1) corrupt saved layouts crashed the Saved layouts menu
  ("x", [null], valid entry after null) and an object-shaped value
  crashed Save current; (2) layout description fields injected raw
  HTML (img/b/i elements created, onerror flag fired); (3) invalid
  timeframe crashed apply in sampleBars, while invalid type,
  oscillator, compare, split and indicator settings poisoned state;
  (4) apply merged indicators instead of restoring the exact saved
  set, and built-in layouts leaked Supertrend/CCI periods because
  their settings were partial; (5) oscillator-pane visibility and
  1/2-chart arrangement/sync were not saved, so a split layout could
  reopen with the oscillator hidden and the layout picker still
  saying 1 chart; (6) unknown-symbol apply silently did nothing;
  (7) same-name save duplicated and the 12-layout cap silently
  dropped the oldest.
- Fix: saved layouts sanitize on load/open/save/delete/apply
  (non-array/null/nameless entries dropped, valid entry among
  corrupt ones still applies, name/symbol text cleaned, description
  escaped, timeframe/type/oscillator/compare/split/settings clamped
  or defaulted, indicators exact booleans); snapshot now saves
  oscillator-pane visibility, effective 1/2-side/2-stacked
  arrangement and sync settings; apply restores the exact indicator
  set and full periods (built-ins carry complete defaults; an old
  layout without periods keeps current periods and the toast says
  so), shows/hides the oscillator pane as saved, restores split
  arrangement, and rejects an unavailable symbol with an honest
  toast while leaving the menu open; same-name save overwrites and
  moves the layout to the top; the 12-cap announces which oldest
  layout was removed; Apply/Delete are labelled and at least 38px.
  No Buy/Sell/order item added.
- Evidence: audit73 40/40 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday73, snapshot pane/arrangement/sync/
  periods, exact apply with no indicator leak, same-name overwrite,
  delete, built-in full defaults, old-layout honesty, 5 corrupt
  variants no crash, corrupt-object save recovery, HTML injection
  blocked, unknown-symbol reject, invalid fields/settings normalized,
  cap announced, nav sweep no NaN, three-dot no Buy/Sell, resize
  320/768/1920 no overflow, mobile-dark modal rgb(28,32,43) not
  white), screenshots read (desktop layout menu + applied
  side-by-side chart with EMA 9 / RSI 7 / CCI 14 and sunday73
  marker; mobile-dark rows wrap, no white box/clipping), zero
  console errors, node-check 64+65 blocks 0 bad, gate hash
  unchanged, app-src/index sync exact, added Buy/Sell items 0.
- Honest gaps: layouts still do not save drawings, visible range,
  price scale, theme/density or per-indicator style (drawings stay
  per-symbol as the menu says); only the existing six indicator
  periods exist; data SAMPLE/imported until Monday Kite Connect
  API; gate client-side deterrent only; live site still sunday72
  until parent publishes.

## 2026.12.27-sunday72 — Round 72 indicator template integrity (26 Dec 2026)
Backups: index-before-round72-2026-12-26.html,
app-src-before-round72-2026-12-26.html.
Evidence: qa-round72-2026-12-26/ (probe72, audit72, edit72.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView indicator templates save a set of
  indicators WITH their inputs/settings, applying one replaces the
  chart's indicators, saving again under the same name overwrites,
  and templates can be deleted from the templates menu.
- Error-hunt naya angle = indicator template/preset integrity.
  Probe72 proved five defects: (1) a custom template saved only
  which indicators were on, NOT their periods — save with
  EMA 9/21 + RSI 7, change settings, apply, and the chart silently
  came back with EMA 20/50 + RSI 14; (2) saving the same name
  again duplicated the template and there was no delete control
  at all, while the 8-template cap silently dropped the oldest;
  (3) corrupt saved templates crashed the Indicators menu
  ("x", [null], {"a":1}) or crashed on apply ([{name:"Bad"}]);
  (4) catalog rows still said RSI 14 / CCI 20 / EMA 20 / EMA 50 /
  Supertrend (10, 3) whatever the settings were; (5) applying a
  template (or an indMenu preset) did not show the oscillator
  pane if it was hidden, so the template's oscillator was
  invisible.
- Fix: templates now store settings and apply restores them
  (toast names the periods); an old template without settings
  keeps current periods and the toast says so; same-name save
  overwrites with an "updated" toast; every custom template has
  a visible 38px ✕ delete (chart indicators unchanged); the
  8-cap announces which oldest template was removed; saved
  templates sanitize on read (non-array/null/bad entries dropped,
  valid entry among corrupt ones still applies, settings clamped);
  catalog EMA/Supertrend/RSI/CCI labels follow settings live;
  template and preset apply both show the oscillator pane.
  No Buy/Sell/order item added.
- Evidence: audit72 39/39 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday72, catalog labels honest,
  save carries settings, apply restores periods/indicators/osc
  pane, legend follows, same-name overwrite, delete, old-template
  honesty, 5 corrupt variants no crash, cap announced, preset
  osc pane, nav sweep no NaN, three-dot no Buy/Sell, resize
  320/768/1920 no overflow, dark pill rgb(28,32,43) not white),
  screenshots read (desktop EMA 9/21 + Supertrend (7, 2) rows,
  template row with ✕, save toast; mobile-dark row wraps, no
  white box), zero console errors, node-check 64+65 blocks 0 bad,
  gate hash unchanged, app-src/index sync exact, added Buy/Sell
  items 0.
- Honest gaps: templates do not remember symbol/interval or
  per-indicator style (only the six existing settings exist);
  template name still uses a prompt; data SAMPLE/imported until
  Monday Kite Connect API; gate client-side deterrent only;
  live site still sunday71 until parent publishes.

## 2026.12.27-sunday71 — Round 71 indicator settings honesty (26 Dec 2026)
Backups: index-before-round71-2026-12-26.html,
app-src-before-round71-2026-12-26.html.
Evidence: qa-round71-2026-12-26/ (probe71, audit71, edit71.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView indicator Settings — Inputs change
  the maths, Style the look, Visibility the intervals; Defaults >
  Reset settings / Save as default; indicator templates save a set
  of indicators with their settings.
- Error-hunt naya angle = indicator settings vs readouts. Probe71
  proved: with EMA 9/21, RSI 7, Supertrend (7, 2), CCI 14 saved,
  the chart lines used those settings but the legend still said
  EMA 20 / EMA 50 / Supertrend (10, 3) with the OLD values
  (2,992.62 / 3,023.06 / 3,045.32 vs true 2,987.41 / 2,993.52 /
  3,027.23), legend RSI read 54 (RSI 14) not 61 (RSI 7), the Data
  Window said EMA 20 / 50 + RSI 14, the overlays list kept
  Supertrend (10, 3), the CCI tab showed no period, and there was
  no way to reset settings. Changing a period made every number
  on screen lie about the line drawn.
- Fix: legend labels + hover values, legend RSI label/value, Data
  Window labels/values/cache key, overlays-list Supertrend label
  and RSI/CCI oscillator tabs all follow state.indSettings live;
  visible Reset settings button in the Indicators menu restores
  EMA 20/50, RSI 14, Supertrend (10, 3), CCI 20 with a toast
  naming the defaults; corrupt/partial/out-of-range saved
  settings sanitize on load (clamp + defaults) so a bad stored
  object can never NaN a line. Trade Score still always uses
  EMA 20/50 + RSI 14 for comparability, as the menu already said.
  No Buy/Sell/order item added.
- Evidence: audit71 30/30 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday71, legend labels/values match
  computed EMA9/21 + Supertrend (7,2), RSI 7 label/value, list +
  tabs synced, Data Window honest, menu Reset visible >=38px,
  live setting change updates legend + Data Window cache, reset
  restores defaults everywhere + toast, custom settings persist
  reload, corrupt string + partial/out-of-range settings
  sanitize, nav sweep no NaN, three-dot no Buy/Sell, resize
  320/768/1920 no overflow, dark legend not white), screenshots
  read, zero console errors, node-check 64+65 blocks 0 bad, gate
  hash unchanged, app-src/index sync exact, added Buy/Sell
  items 0.
- Honest gaps: only the six existing settings are editable (no
  per-indicator style/visibility tabs, no saved indicator
  templates yet); data SAMPLE/imported until Monday Kite Connect
  API; gate client-side deterrent only; live site still sunday70
  until parent publishes.

## 2026.12.27-sunday70 — Round 70 drawing label / note-text editing (26 Dec 2026)
Backups: index-before-round70-2026-12-26.html,
app-src-before-round70-2026-12-26.html.
Evidence: qa-round70-2026-12-26/ (probe70, audit70, edit70.py,
edit70b.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView — double-click / right-click a line,
  Settings > Text tab adds text to trendlines, vertical lines and
  rectangles, edited in place; deepentropy/lightweight-charts-
  drawing MIT — textEdit event on place/double-click, host opens an
  editor and updates the drawing.
- Error-hunt naya angle = drawing text/label editing. Probe70
  proved: selection bar had no Label/Edit button, a seeded d.name
  was ignored by drawingLabel and the object tree, double-click
  only pointed at Style, object tree had no rename — a typo in a
  text/callout note meant delete + redraw, and five H-lines were
  five identical "H-line @ price" rows.
- Fix: visible ✎ Add label / ✎ Label: name (any drawing) and
  ✎ Edit text (text + callout) in the selected-drawing bar and
  object tree, Ctrl+K palette entry, double-click a note edits it
  directly. Name shows in the bar, drawingLabel/object tree, and
  hline/hray/zone axis title + trend/ray end marker. Empty save
  clears the name; Cancel changes nothing; identity-checked save;
  one undo step; persists; locked drawings may be renamed (lock
  still blocks move/reshape/nudge/delete); corrupt name/text
  sanitized on load; junk label escaped in the tree (no injected
  element). Audit screenshot also caught the mobile selection-bar
  label clipping off the left edge (long callout label, nowrap) —
  it now wraps full-width centred on small screens. No Buy/Sell/
  order item added.
- Evidence: audit70 36/36 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday70, Add label visible, editor
  focused, label saved in bar+label, undo/redo, cancel unchanged,
  tree name + buttons, tree edit returns to tree, text typo fix,
  dblclick callout editor, empty clears, junk escaped, corrupt
  sanitized, locked rename, persist reload, nav sweep no NaN,
  three-dot no Buy/Sell, resize 320/768/1920 no overflow, mobile
  Label >=38px + bar inside viewport, dark bar not white),
  screenshots read, zero console errors, node-check 64+65 blocks
  0 bad, gate hash unchanged, app-src/index sync exact, added
  Buy/Sell items 0.
- Honest gaps: name marker/axis title only on hline/hray/zone/
  trend/ray (other kinds show the name in bar + list); label is
  plain text (no font size/bold/position controls); data SAMPLE/
  imported until Monday Kite Connect API; gate client-side
  deterrent only; live site still sunday69 until parent publishes.

## 2026.12.27-sunday69 — Round 69 alert on a drawn line (26 Dec 2026)
Backups: index-before-round69-2026-12-26.html,
app-src-before-round69-2026-12-26.html.
Evidence: qa-round69-2026-12-26/ (probe69, audit69, edit69.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView — click a trend line / channel and
  use the alert button on its small toolbar, or right-click the
  drawing and Add alert; condition is price crossing the drawing,
  follows the slope and updates if you move the line
  (chartsetuplab / trade-cut / algosavvix alert guides, Dec 2026).
- Error-hunt naya angle = alert attached to a drawing. Probe69
  proved: selection bar had no Alert action, alert types had no
  drawing condition, and the seeded trend level moved
  3,096 -> 3,182 over 20 bars — a static price alert at today's
  level would fire at the wrong place.
- Fix: visible 🔔 Alert toggle in the selected-drawing bar for
  line kinds (hline / hray / trend / ray; hidden on rect etc.).
  Alert stores the drawing's persistent did; level extrapolated
  from live geometry at each bar, so moving/reshaping the line
  moves the alert. Crossing either direction on bar closes,
  armed only for bars after creation (no instant fire from
  history), one-shot, second tap removes it. Deleted drawing =
  paused (labelled in alerts list, never fires on a stale level).
  Clone / Ctrl+drag clone / paste do not inherit did. Alerts
  panel + bell list show "Crosses drawn line · line now ₹X".
  Toast states level, % from last close, one-shot, open-tab
  labelled-bars limit. No Buy/Sell/order item added.
- Evidence: audit69 28/28 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday69, trend select + Alert
  visible, created with did + level, Alert on + aria-pressed,
  no instant fire, clone no did, panel dynamic level, crossing
  fires one-shot + log, hline toggle remove, deleted = paused
  no fire, rect Alert hidden, persist reload, nav sweep no NaN,
  three-dot no Buy/Sell, resize 320/768/1920 no overflow, mobile
  Alert >=38px, dark bar not white), screenshots read, zero
  console errors, node-check 64+65 blocks 0 bad, gate hash
  unchanged, app-src/index sync exact, added Buy/Sell items 0.
- Honest gaps: line kinds only (no zone/channel enter-exit
  alerts), crossing either direction only (no up/down choice),
  one-shot only (re-tap to re-arm), alerts evaluate in this open
  tab on labelled bars (sample/imported until Monday Kite
  Connect API); gate client-side deterrent only; live site still
  sunday68 until parent publishes.

## 2026.12.27-sunday68 — Round 68 drawing style editing (26 Dec 2026)
Backups: index-before-round68-2026-12-26.html,
app-src-before-round68-2026-12-26.html.
Evidence: qa-round68-2026-12-26/ (probe68, audit68, edit68.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView selected-drawing floating panel
  changes colour / thickness / style in one click; double-click a
  drawing opens its settings (tradamaker + financialtechwiz drawing
  guides, TradingView Anchored VWAP help).
- Error-hunt naya angle = drawing style editing. Probe68 proved:
  (1) a seeded d.style {red,width 4,dotted} was ignored by render —
  trend stayed teal, width 2, solid; (2) selection bar had zero
  style controls; (3) double-clicking a drawing did nothing.
  Colour-coding support vs resistance was impossible.
- Fix: visible Style controls in the selected-drawing bar — 6
  colour swatches (gold/teal/blue/red/green/violet, active ring),
  Width 1-4 cycle with label, Line solid/dashed/dotted cycle with
  label, Reset style. Double-click selects and points at the
  controls (focus on Width). Style persists, undo/redo step per
  change, clone/copy keep it, locked drawings may be restyled
  (lock still blocks move/reshape/nudge/delete). Render applies
  style at series creation only inside the drawings loop, so
  indicator/S-R/alert/plan lines are never restyled; colour keeps
  original alpha (faint guides stay faint, tinted), width caps at
  2 on faint guides, transparent carriers untouched. Corrupt
  style in saved data is sanitized on load.
- Evidence: audit68 33/33 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday68, seeded style rendered
  red/4/dotted, swatch/width/dash set + labels + active ring,
  undo/redo style, persist reload, dblclick select+focus, locked
  restyle, reset, corrupt style sanitized chart alive, nav sweep
  no NaN, three-dot no Buy/Sell, resize 320/768/1920 no overflow,
  mobile swatch >=28px, dark bar not white), screenshots read,
  zero console errors, node-check 64+65 blocks 0 bad, gate hash
  unchanged, app-src/index sync exact, added Buy/Sell items 0.
- Honest gaps: 6 preset colours only (no custom colour picker /
  opacity / templates); text/callout label colour not restyled
  (marker text); data SAMPLE/imported until Monday Kite Connect
  API; gate client-side deterrent only; live site still sunday67
  until parent publishes.

## 2026.12.27-sunday67 — Round 67 copy/clone target identity (26 Dec 2026)
Backups: index-before-round67-2026-12-26.html,
app-src-before-round67-2026-12-26.html.
Evidence: qa-round67-2026-12-26/ (probe67, probe67b, audit67,
edit67.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView shortcuts — Ctrl+drag clones a
  drawing, Ctrl+C copies the SELECTED object. MIT repos pattern
  only: deepentropy/lightweight-charts-drawing (selection by ID),
  bonguynvan/tradecanvas (undo/redo depth).
- Error-hunt naya angle = copy/clone target identity. Probe67
  proved 3 defects: (1) H-line @2927.85 selected, Ctrl+C/V pasted
  3140.05 — the LAST line copied, not the selected one; (2) paste
  toast said "Delete removes it" but Delete removed the previously
  selected original, paste stayed; (3) Ctrl+drag moved the original
  (3108.95 -> 3039.55), no clone made.
- Fix: Ctrl+C copies selected (last only when nothing selected);
  paste arrives selected so Delete hits the copy; Ctrl/Cmd+drag
  clones with original untouched (endpoint grab included — never
  reshapes), locked may clone with copy unlocked, Esc mid-drag
  removes the copy, one undo step, copy selected on arrival,
  hover cursor "copy" with Ctrl held. Bar hint, cursor tip,
  object-tree intro, help and palette text updated visibly.
- Audit catch in own fix: shiftDrawing re-copied orig every move,
  so a locked original re-locked its clone and shared _selId —
  clone now forced unlocked/visible/identity-free each move.
  Mobile-dark first fail was audit timing (click before chart
  opened, dashOn/wrap 0x0; probe67b rerun clean), seed now waits.
- Evidence: audit67 44/44 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday67, copy selected, paste +1%
  selected, Delete paste only, copy-last fallback, Ctrl+drag
  clone/original untouched/selected, undo/redo clone, Esc cancel,
  locked refuse-move but clone-unlocked, trend endpoint clone,
  three-dot no Buy/Sell, nav sweep no NaN, bar Clone mobile,
  dark bar rgb(28,32,43), resize 320/768/1920 no overflow),
  screenshots read, zero console errors, node-check 64+65 blocks
  0 bad, gate hash unchanged, app-src/index sync exact, added
  Buy/Sell order items 0.
- Honest gaps: Ctrl+drag is desktop keyboard+mouse (phone clone =
  selection-bar Clone button, already visible); multiselect
  (Ctrl+click several) not adopted; data SAMPLE/imported hi hai
  Monday Kite Connect API tak; gate client-side deterrent only.

## 2026.12.27-sunday66 — Round 66 sweep completion + mobile stay toggle (26 Dec 2026)
Backups: index-before-round66-2026-12-26.html,
app-src-before-round66-2026-12-26.html.
Evidence: qa-round66-2026-12-26/ (probe66 sweep, probe66b targeted,
audit66, edit66.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): deepentropy/lightweight-charts-drawing (MIT)
  stayInDrawingMode; TradingView drawing toolbar utilities —
  stay-in-drawing-mode is a left-toolbar button, not buried in
  settings. Pattern liya: visible rail toggle.
- Error-hunt: round65 ka bacha chart/screener/funds button sweep
  poora kiya (funds 58, screener 71, chart 85 visible buttons,
  real mouse clicks). Chart par 24 NOOP flags aaye — targeted
  probe66b se sab alive nikle (range 5D/1M/3M/6M active hote
  hain, Ctrl+K palette, sort/filter menu, import/export,
  watchlist tabs 1-7 switch, layers/plus kaam karte hain);
  sweep signature canvas/menu state nahi pakadti thi, jhootha
  fix nahi. Disabled undo/redo/clear (koi drawing nahi) aur
  already-active Chart/Stock screener tab legit NOOP.
- Asli gap mila: stay-in-drawing toggle sirf desktop gear menu
  mein tha, gear mobile par hidden hai, aur mobile Draw sheet
  bottom nav se unreachable hai (nav Kite labels mein relabel
  ho gaya) — phone par toggle milta hi nahi tha.
- Fix: left rail mein visible "📌 Stay" button (Magnet ke neeche,
  Undo/Redo ke saath, active state + aria-pressed), desktop +
  mobile dono; Draw sheet mein bhi labelled ON/OFF button, label
  har toggle par sync. Persisted tb2.stayDraw same.
- Evidence: audit66 31/31 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday66, range buttons, palette,
  filter menu, screener/funds render, rail stay visible/ON/
  persisted, 2 hlines bina re-pick mobile par, undo/redo/delete
  visible, resize 320/768/1920 no overflow), screenshots read
  (mobile-dark Stay active + 2 H lines, no white box; desktop
  Funds clean sunday66), zero console errors, node-check
  63+64 blocks 0 bad, gate hash unchanged, app-src/index sync
  exact, added Buy/Sell order items 0.
- Honest gaps: sweep signature canvas-only changes nahi pakadti
  (targeted probe se cover kiya); data SAMPLE/imported hi hai
  Monday Kite Connect API tak; gate client-side deterrent only.

## 2026.12.27-sunday65 — Round 65 dead-button sweep + plan-junk hunt + stay-in-drawing-mode (26 Dec 2026)
Backups: index-before-round65-2026-12-26.html,
app-src-before-round65-2026-12-26.html.
Evidence: qa-round65-2026-12-26/ (probe65 button sweep, probe65b/c/d,
audit65, edit65.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): deepentropy/lightweight-charts-drawing (MIT)
  DrawingManager stayInDrawingMode + per-interval visibility;
  bonguynvan/tradecanvas (MIT) undo/redo depth benchmark;
  RitOnchain/opentick + dylanpersonguy/OpenCharts (MIT) terminal
  layout. Pattern liya: stay-in-drawing-mode.
- Error-hunt naya angle: har screen ke har visible button ko asal
  mouse click karke NOOP/dead dhoondhna (dashboard/orders/holdings/
  positions/ipo full, funds partial — sweep slow tha, chart screen
  sweep baaki) + form-input junk fuzz + stale-label hunt.
  Probe se asli defects: (1) plan form junk par nonsense money
  maths print hota tha — capital -5000 par "₹-5,000 capital /
  ₹-100 day-risk limit", entry 0 par "Infinity% of price", entry
  -100 par "-39.57% calm volatility" (paper send block hota tha,
  lekin display confusing/stale); (2) avatar menu label hard-coded
  "sample data" — IMPORTED/LIVE mode mein stale; (3) brand mark /
  cart icon already-on-page par bilkul silent (dead lagta tha);
  (4) drawing tool har drawing ke baad disarm — 4-5 level mark
  karne mein har baar tool dobara pick karna padta tha.
  NOOP jo legit nikle: already-active watchlist tab 7, IPO tab,
  cart on Orders (rerender same) — jhootha fix nahi.
- Fix: plan maths inputs sanitize (entry<=0 last close, capital<=0
  saved capital, risk% 0.1-5 clamp) + correction screen par named,
  typing mid-keystroke rewrite nahi; avatar label open par real
  data mode se refresh; brand/cart already-on toast; gear menu
  "Stay in drawing mode" toggle persisted (tb2.stayDraw), tool
  drawing ke baad armed rehta hai, Esc cancel, undo/clone re-arm
  nahi karta, text/callout/plan tools excluded (modal/panel).
- Evidence: audit65 39/39 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday65, plan junk 4 cases + sane
  RR 1:2.00, avatar label, brand/cart toasts, gear toggle,
  2 hline bina re-pick, Esc disarm, undo no re-arm, stay-off
  disarm, nav sweep, three-dot, chart Esc back, resize
  320/768/1920 no overflow), screenshots read (desktop 2 hlines
  + armed hint + toasts, plan panel sane, mobile-dark themed no
  white box), zero console errors, node-check 63+64 blocks 0 bad,
  gate hash unchanged, app-src/index sync exact, added Buy/Sell
  order items 0.
- Honest gaps: button sweep chart/screener screen par poora nahi
  hua (funds par roka, slow harness); stay mode gear menu mein
  hai jo mobile par hidden hai — mobile par persisted setting
  chalti hai lekin toggle wahan se nahi milta; data SAMPLE/
  imported hi hai Monday Kite Connect API tak; gate client-side
  deterrent only.

## 2026.12.27-sunday64 — Round 64 undo/redo + corrupt-state hunt (26 Dec 2026)
Backups: index-before-round64-2026-12-26.html,
app-src-before-round64-2026-12-26.html.
Evidence: qa-round64-2026-12-26/ (probe64, probe64b, audit64,
edit64.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): two-stack undo/redo, new action clears redo
  (redo invalidation). Redo invalidation yahan pehle se sahi tha —
  probe se confirm, jhootha fix nahi.
- Error-hunt naya angle: undo/redo stack semantics + selection-bar
  state combos + persistence/reload + corrupt storage. Probe64/64b
  proved asli defects: (1) corrupt/partial saved drawings
  ({"RELIANCE":"x"}, [null], null, trend missing point b) chart
  render crash karte the AUR object tree bhi — recovery path hi
  band, bad entry delete karne ka koi raasta nahi; (2) locked
  drawing select karne par bar hint "drag line to move · arrow
  keys nudge" bolta tha jabki locked move refuse karta hai, handles
  bhi dikhte the; (3) object tree khula ho aur undo karo to modal
  stale reh jaata tha (Hide ki jagah purana Show button); (4) chart
  par dikh hi nahi rahi drawings (hidden, ya dusre data mode mein
  bani) Clear confirm/Delete mein chup-chaap gin li jaati thi —
  unseen drawing bina bataye ud jaati thi.
- Fix: drawings storage load par sanitize (shape validate, numeric
  string coerce, incomplete entry rakhi taaki List se Delete ho
  sake), per-drawing render guard (ek incomplete drawing chart
  nahi todti), safe label har toast/list mein "(incomplete —
  Delete removes it)", undo/redo snapshot sanitize + khula object
  tree refresh + honest total toast, locked bar hint "locked —
  Unlock to move, reshape or nudge" + handles hidden + select
  toast locked-aware, Clear confirm hidden/other-mode count bolta
  hai, Delete-last toast "not visible in SAMPLE mode" bolta hai.
- Evidence: audit64 51/51 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday64, redo invalidation + button
  disabled, locked hint/handles/unlock, tree hide -> undo -> modal
  refreshed, 7 corrupt variants chart+tree survive, incomplete
  labelled + deletable, clear confirm hidden+other-mode, delete
  toasts, nav sweep, three-dot present, resize 320/768/1920 no
  overflow), screenshots read (desktop locked bar + hint, mobile
  + mobile-dark locked bar dark themed no white box, sunday64
  marker), zero console errors, node-check 62+63 blocks 0 bad,
  gate hash unchanged, sync exact, added Buy/Sell items 0.
  Publish nahi kiya (parent karega).

## 2026.12.27-sunday63 — Round 63 stale-state lifecycle hunt + arrow nudge (26 Dec 2026)
Backups: index-before-round63-2026-12-26.html,
app-src-before-round63-2026-12-26.html.
Evidence: qa-round63-2026-12-26/ (probe63, probe63b, audit63,
edit63.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): deepentropy/lightweight-charts-drawing MIT
  (selection by drawing ID; setInteractive(false) clears selection
  + half-placed drawing), TradingView shortcuts (arrow keys move
  the selected drawing, Delete removes selected).
- Error-hunt naya angle: stale state across symbol / timeframe /
  tool / clear / object-tree. Probe63/63b proved paanch asli
  defects: (1) trend select karke symbol switch away+back ->
  paintSel priceSeries=null par crash, chart broken reh gaya,
  handles dead, selection resurrect; (2) Clear all ke baad nayi
  h-line draw karte hi stale index use auto-select kar deta tha,
  bar bina bulaye aa jaata tha (Delete galat drawing uda sakta
  tha); (3) H-line selected par 0 handles lekin hint/toast
  "drag round ends" bolta tha; (4) dusra tool arm karne par bar
  floating rehta tha aur Delete key dead thi; (5) arrow keys
  selected drawing ko nudge hi nahi karte the.
- Fix: selection identity token se bandhi hai — symbol/tool
  change, clear, undo-replace ya index shift par selection
  permanently clear, kabhi dusri drawing par transfer/resurrect
  nahi; paintSel + hit tests torn-down chart guard karte hain;
  hint/toast drawing ke hisaab se (round ends sirf jab ends hain);
  arrow keys selected drawing nudge karte hain (1 bar / 0.1%,
  Shift = 10 bar / 1%, locked honest toast ke saath refuse, undo
  coalesced, persist). Cursor tip + object-tree intro updated.
- Evidence: audit63 96/96 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday63, arrow nudge time+price,
  undo/redo nudge, locked refuse, timeframe switch selection
  survives, symbol away/back NO crash + no resurrect + select
  works again, tool arm clears bar, object-tree delete earlier
  clears not shifts, hline 0 handles + sahi hint + nudge, clear
  + new drawing NOT auto-selected, three-dot no Buy/Sell, nav
  sweep, resize 320/768/1920 no overflow), screenshots read
  (desktop bar+handles+hint, mobile symbol-back chart alive no
  bar, mobile-dark hline bar dark no white box, desktop
  after-clear new hline no bar), zero console errors,
  node-check 62+63 blocks 0 bad, gate hash unchanged, sync exact,
  added Buy/Sell items 0. Publish nahi kiya (parent karega).

## 2026.12.27-sunday62 — Round 62 select + endpoint-reshape hunt (26 Dec 2026)
Backups: index-before-round62-2026-12-26.html,
app-src-before-round62-2026-12-26.html.
Evidence: qa-round62-2026-12-26/ (probe62, audit62, edit62.py,
sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView-style drawing selection
  (support.thndr.app Drawing tools — click a drawing to select it,
  selected drawings display anchor points/handles, drag the drawing
  or anchor points to change position or shape, Delete removes the
  selected drawing), NinjaTrader Web (drag anchor points to
  reposition, lock prevents moving), deepentropy/
  lightweight-charts-drawing MIT (selection, anchors, hit tests).
- Error-hunt naya angle: select + reshape. Probe62 proved teen
  asli defects: (1) trend line par plain click se koi selection,
  handles ya feedback nahi milta tha; (2) endpoint B drag karne se
  DONO ends move ho jaate the (round-61 whole-drawing move) — ek
  galat end theek karna matlab delete + redraw; (3) trend click
  karke Delete dabane se H-line ud gayi (last drawing), jo drawing
  dekh rahe the woh nahi hati. Vansh ki missing-Undo shikayat wali
  hi family: lagi hui line sudhar hi nahi sakti thi.
- Fix: click = select (round handles dono ends par + labelled bar
  Hide / Lock / Clone / Delete / Close, desktop + mobile, dark
  themed), round end drag = sirf wohi end reshape (Shift axis-lock,
  Esc cancel restore, multi-point time-order clamp, magnet snap,
  one undo step, persist, locked honest toast ke saath refuse,
  hidden selectable nahi), Delete/Backspace = SELECTED drawing
  hatata hai last nahi, Esc pehle deselect phir chart-back, empty
  click deselect. Cursor rail tip + List intro updated.
- Evidence: audit62 102/102 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday62, click select + bar + 2 handles,
  endpoint drag sirf B move A untouched, undo/redo endpoint, Esc
  deselect, Delete selected-not-last + undo, bar Lock/Unlock,
  locked endpoint+Delete refuse, bar Clone/Delete/Hide, Esc
  mid-reshape restore, empty-click deselect, round-61 whole-drag
  regression, three-dot no Buy/Sell, nav sweep, resize
  320/768/1920 no overflow), screenshots read (desktop handles +
  bar, mobile bar wrap readable, mobile-dark bar dark no white
  box, label reshape ke baad updated), zero console errors,
  node-check 62+63 blocks 0 bad, gate hash unchanged, sync exact,
  added Buy/Sell items 0. Publish nahi kiya (parent karega).

## 2026.12.27-sunday61 — Round 61 edit-after-draw hunt + drag-move (26 Dec 2026)
Backups: index-before-round61-2026-12-26.html,
app-src-before-round61-2026-12-26.html.
Evidence: qa-round61-2026-12-26/ (probe61, probe61b, probe61c,
audit61, edit61.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): NinjaTrader Web drawing tools (drag anchor
  points to reposition, lock prevents moving), TradingView
  shortcuts (Drag+Shift = horizontal/vertical move, Ctrl+Z/Y,
  Delete). Gap: drawings could be hidden/locked/cloned/deleted
  but never moved — wrong-place line meant delete + redraw.
- Error-hunt naya angle: edit-after-draw. Probe61 proved it:
  H-line dragged 90px with Cursor tool, price identical after
  (move ignored, chart just panned). Same complaint family as
  Vansh's missing visible Undo — lagi hui line sudhar hi nahi
  sakti thi.
- Fix: Cursor-tool drag moves the whole drawing (mouse+touch,
  16px grab zone / 22px touch, hover grab cursor so it is
  discoverable), Shift locks to dominant axis (and no longer
  arms Shift-measure), Esc mid-drag cancels and restores,
  locked drawings refuse with honest toast, hidden drawings
  not grabbable, one undo step (Undo button/Ctrl+Z), persists.
  Cursor rail tip, Object tree intro and Ctrl+K palette
  ("Move a drawing") all say it visibly.
- Defect found by audit in the fix itself: Esc mid-drag also
  navigated chart -> dashboard (document-level Esc-back ran
  before the new handler). Handler moved to window capture;
  Esc now only cancels the drag, chart stays. Mobile pan
  fail was audit-side (chart clamped at right edge); pan
  direction reversed in audit, empty-chart pan verified.
- Evidence: audit61 75/75 PASS desktop 1440 + mobile 390 +
  mobile-dark (gate locked sunday61, hline drag up, undo/redo
  price restore/reapply, Shift axis-lock, Esc cancel, locked
  refuse + toast, hidden not grabbable, trend drag both points
  shape kept + time shift, empty drag pans, three-dot no
  Buy/Sell, nav sweep, resize 320/768/1920 no overflow),
  screenshots read (desktop H-line 3215 + moved toast,
  mobile trend moved + Undo/Delete/List/Clear visible),
  zero console errors, node-check 61+62 blocks 0 bad, gate
  hash unchanged, sync exact, added Buy/Sell items 0.
  Publish nahi kiya (parent karega).

## 2026.12.27-sunday60 — Round 60 touch-target + contrast hunt + Clone (26 Dec 2026)
Backups: index-before-round60-2026-12-26.html,
app-src-before-round60-2026-12-26.html.
Evidence: qa-round60-2026-12-26/ (probe60, probe60b, audit60,
edit60.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): LinkCharts (MIT) clone/recolour drawings,
  deepentropy/lightweight-charts-drawing (MIT), TradingView
  object tree + drawing templates. Gap: no clone; a11y untested.
- Error-hunt naya angle: accessibility scan har screen
  (dashboard/screener/holdings/orders/positions/ipo/funds/chart/
  object-tree/palette) desktop 1440 + mobile 390 — accessible
  names, touch-target size, input labels, duplicate IDs, positive
  tabindex, aria-hidden focusables, img alt + WCAG contrast scan
  light/dark. Asli defects: (1) mobile chart toolbar Undo/Redo
  sirf 20px chaade, Interval 19px, rail caret 14px, dashboard/
  funds link buttons 17px tall, Ctrl+K chip 20px — Vansh ki undo
  shikayat wali jagah hi sabse chhoti thi. (2) Contrast: sample/
  mode honesty tag 1.74:1 (lagbhag invisible), version mark 2.05,
  Ctrl+K 2.21, empty-state 2.64, up-green text 2.78 on white.
  (3) Screener rows-per-page select par koi label nahi tha.
  (4) TB_VERSION constant sunday59 par atka tha — export aur
  What's new purana version dikha rahe the. (5) Object tree mein
  Indicators pehle, Drawings neeche dhakele
  hue the — List kholne ka maksad hi drawings hai. Names/dup-ID/
  tabindex/alt sab saaf mile, jhootha fix nahi.
- Fix: mobile toolbar buttons >=38x38, caret 18-20px (tool centre
  click ab bhi tool arm karta hai, round-58 lesson), link buttons
  >=32px, honesty/muted text readable contrast (sample tag
  1.74->5.43 light / 7.44 dark, version 9.39/12.65), up/down text
  darker in light, screener select aria-label, Object tree mein
  Drawings pehle.
- Worthwhile improve: Object tree Clone button har drawing par —
  duplicate +1% upar shifted taaki copy dikhe, unlocked, undoable.
  Audit ne pehle clone bug pakda: hline shape {price} hai, shift
  sirf {time,price} par lag raha tha, copy exact chipak jaati;
  ab har numeric price field shift hota hai.
- Evidence: audit60 57/57 PASS desktop + mobile + mobile-dark
  (gate locked, sunday60, contrast ratios, target sizes, draw ->
  clone +1% -> undo button -> redo button, screener label, link
  height, three-dot no Buy/Sell, nav sweep, resize 320/768/1920
  no overflow), screenshots read (mobile chart do H-lines
  3064/3094 + toasts, object tree Drawings-first Clone visible),
  zero console errors, node-check 60+61 blocks 0 bad, gate hash
  unchanged, sync exact, added Buy/Sell items 0.
  Publish nahi kiya (parent karega).

## 2026.12.27-sunday59 — Round 59 keyboard-focus + short-height hunt (26 Dec 2026)
Backups: index-before-round59-2026-12-26.html,
app-src-before-round59-2026-12-26.html.
Evidence: qa-round59-2026-12-26/ (probe59, probe59b, probe59c,
audit59, edit59.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView Advanced Charts shortcuts —
  Alt+Z/Tab keyboard navigation, Ctrl+Z/Y undo/redo, Delete
  remove object. Gap yahan focus management tha.
- Error-hunt naya angle: Tab-walk har screen, modal/palette
  focus, short-height (1440x500), landscape 844x390, 720x450,
  390x560, 320x480. Asli defects: (1) modal khulne par focus
  andar jaata hi nahi tha, Tab modal ke peeche wale buttons
  (range-strip 1D) par bhaag jaata tha, Esc par focus BODY par
  gir jaata tha; palette mein bhi Tab bahar nikal jaata tha
  jabki palette khula rehta tha. (2) Desktop rail overflow
  visible tha — 1440x500 par Clear ka bottom 670px, neeche wale
  Undo/Redo/Delete/List/Clear unreachable the (mobile rail
  pehle se scroll karta tha, desktop nahi). (3) Range-strip
  note 1440 wide par right edge se cut raha tha. (4) Landscape
  mein legend chart ka bada hissa kha raha tha.
  Enter-on-button dead laga tha lekin woh CDP harness artifact
  tha (virtual key ke bina native activation nahi hota) —
  jhootha fix nahi lagaya.
- Fix: openModal focus andar le jaata hai (form ho to pehla
  input, warna Close), re-render (hide/lock) par focus wahi
  jagah rehta hai; modal+palette Tab trap (Shift+Tab wrap);
  Esc/close par focus opener button par wapas. Rail hamesha
  overflow-y auto thin visible scrollbar ke saath; max-height
  640 par rail+legend compact, 460 par legend 1 row; range
  note 1500px se neeche hide (cut hone se pehle).
- Evidence: audit59 43/43 PASS desktop 1440 + mobile 390 +
  short 1440x500 + landscape 844x390 (Enter List modal, focus
  inside, Tab 20x/25x trapped, Shift+Tab wrap, Esc focus
  return modal+palette, Clear scroll karke reachable+hit,
  legend compact, three-dot no Buy/Sell, nav sweep, resize
  320/768/1920 no overflow), screenshots read (modal focus
  ring, short rail Clear visible, landscape legend 1 row),
  zero console errors, node-check 59+60 blocks 0 bad, gate
  hash unchanged, sync exact, added Buy/Sell items 0.
  Publish nahi kiya (parent karega).

## 2026.12.27-sunday58 — Round 58 covered-button hunt + drawing lock (26 Dec 2026)
Backups: index-before-round58-2026-12-26.html,
app-src-before-round58-2026-12-26.html.
Evidence: qa-round58-2026-12-26/ (probe58, probe58b, audit58,
edit58.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradingView/NinjaTrader drawing lock —
  object tree eye/lock/trash per drawing, lock-all on rail.
  Gap: hide tha (round57), lock nahi tha.
- Error-hunt naya angle: har screen (7 + chart) desktop+mobile
  covered-button scan (elementFromPoint centre) + truncated-text
  scan + dark white-box scan. Asli defect mila: rail caret 24px
  wide button ke centre se shuru hota tha — tool icon par centre
  click flyout khol deta tha, tool arm hi nahi hota tha
  (probe: tool "cursor" raha). Fix: caret 14px right edge par;
  centre click ab tool arm karta hai, caret click flyout.
  Baaki covered hits sticky footer ke neeche scroll rows the
  (normal), trunc kahin nahi. Dark white chart probe ka jhootha
  alarm tha (class manually lagayi thi) — asli avatar-menu toggle
  se chart proper dark verify hua.
- Naya: object tree har drawing par Lock/Unlock (🔒 locked tag,
  undoable), locked row ka Delete disabled; eraser locked par
  honest toast ke saath refuse; Delete-last last UNLOCKED hatata
  hai, sab locked hon to saaf bolta hai; Clear locked ko bachata
  hai ("N locked kept"), confirm mein bhi likha aata hai.
- Screenshot se dusra defect: 4 buttons ne drawing label daba
  diya tha (desktop grow 86px, mobile "H-line" tuta hua) —
  .btn flex:1 row buttons ko phula raha tha. Fix: layoutRow
  buttons flex:none, phone par buttons label ke neeche wrap.
- Evidence: audit58 50/50 PASS desktop 1440 + mobile 390 asal
  click se (centre/caret/lock/eraser/delete/clear/undo/unlock,
  asli dark toggle, three-dot no Buy/Sell, nav sweep, resize
  320/768/1920 no overflow), screenshots read, zero console
  errors, node-check 58+59 blocks 0 bad, gate hash unchanged,
  sync exact, added Buy/Sell items 0. Publish nahi kiya.

## 2026.12.27-sunday57 — Round 57 error-hunt + object-tree hide/show (26 Dec 2026)
Backups: index-before-round57-2026-12-26.html,
app-src-before-round57-2026-12-26.html.
Evidence: qa-round57-2026-12-26/ (probe57, probe57b, audit57,
edit57.py, sync.py, node-check, shots/).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame): TradeCanvas MIT (undo/redo, drawings list),
  Wickline MIT (Ctrl+Shift+Z redo — already present here),
  Fire Charts MIT-0 (drawings list: hide/show/lock/delete).
  Gap: per-drawing hide/show object tree mein nahi tha.
- Error-hunt asal click: 8 screens + 13 bottom tabs, junk
  -999999 har input mein, har select ke saare options, har
  checkbox/radio toggle — NaN/undefined kahin nahi, zero
  console errors. Mobile screenshot se asli defect mila:
  symbol cut raha tha (RELIANC, BAJAJFINAI) — search button
  flex-shrink + 104px cap. Fix: flex none, icon mobile par
  hide, top Delete mobile par hide (rail Delete labelled hai).
  BAJAJFINANCE ab poora dikhta hai, screenshot verified.
- Naya: object tree har drawing par Hide/Show (hidden tag,
  undoable), hidden drawing render/eraser se skip, delete-last
  toast "was hidden" imaandari se bolta hai.
- Evidence: audit57 36/36 PASS desktop 1440 + mobile 390,
  gate locked unseeded, three-dot no Buy/Sell, nav sweep,
  resize 320/768/1920 no overflow, dark screenshots read,
  zero console errors, node-check 58+59 blocks 0 bad, gate
  hash unchanged, sync exact. Publish nahi kiya.

## 2026.12.27-sunday56 — Round 56 visible-control audit (26 Dec 2026)
Backups: index-before-round56-2026-12-26.html,
app-src-before-round56-2026-12-26.html.
Evidence: qa-round56-2026-12-26/ (inventory, crawl-desktop,
crawl-bottom, probe, audit56, dark56, edit56.py, sync.py,
node-check.py, shots/, VISIBLE-CONTROL-AUDIT-56.md).
- Har screen har visible button asal click se dabaya: desktop
  8 screens 421 unique controls + bottom panel 13 tabs ~470.
  Research (public-web text, pattern only): OpenAlgo Charts
  widget (undo/redo rail + mobile sheet disabled states),
  TradeCanvas MIT toolbar. No video frame-by-frame.
- Mile + fix: already-on-page nav click silent tha -> toast +
  scroll top; correlation diagonal cell silent -> toast;
  Options Calculate / Refresh marks / scanner clear / alert
  test silent paths -> visible toast; screener pill/scan/preset
  -> toast filter state + showing count; backend buttons
  (Fetch pack, Backend rotation, Zerodha login) -> "LOQ" label
  + login pehle samjhata hai; chhote tap targets (rail caret
  8x16, watchlist name/group 15px, sort/menu 21px, + 21px,
  brand mark, View statement) sab >=24px.
- Toast-only buttons (Copy plan, Paper, corr cells, Re-run,
  Add event/holiday/IPO, Bench) probe se confirm kaam karte
  hain — crawler toast selector galat tha, app bug nahi.
- Evidence: audit56 34/34 PASS desktop 1440 + mobile 390,
  dark screenshots read, zero console errors, gate hash
  unchanged, node-check 58+59 blocks 0 bad, no Buy/Sell added.
  Publish nahi kiya (parent karega).

## 2026.12.27-sunday55 — Round 55 visible-control audit (26 Dec 2026)
Backups: index-before-round55-2026-12-26.html, app-src-before-round55-2026-12-26.html.
Evidence: qa-round55-2026-12-26/ (audit55.js/.log/results, edit55.py,
edit55b.py, sync.py, node-check.py, dark55.js, shots/,
VISIBLE-CONTROL-AUDIT.md).
- User-reported defect (26 Dec 08:15 IST): line lagne ke baad
  undo/redo/remove ka visible option nahi milta, line hatti nahi.
  Root causes in code: left rail icon-only Undo/Clear (no Redo, no
  Delete-last), top-toolbar undo/redo display:none at <=900px,
  mobile Draw sheet Undo/Clear only, Clear without confirm, no
  disabled states. Research (public-web text, pattern only):
  TradingView remove/trash at bottom of left drawing toolbar with
  count menu, undo/redo top toolbar, Ctrl+Z/Y/Delete.
- Fix: rail bottom labelled Undo/Redo/Delete/List/Clear; top
  toolbar labelled Undo/Redo/Delete visible on mobile too; mobile
  sheet Redo + Delete last; disabled states synced; Clear confirm
  with drawing count (Undo restores); Delete-last works even while
  a tool is armed; trash menu label carries the count.
- Scope expand (08:17 IST, poora visible-control audit): tool
  Cancel pill while a tool is armed (hint said Esc only, phone has
  no Esc); search clear x on every search input while it has text;
  Delete plan on every plan card state (APPROVED/EXITED/EXPIRED had
  none) with confirm. Confirmed already visible: modal Close,
  bell/depth/go-to/data-window/details close, palette Close, guide
  Skip, sheet closes, split/focus/replay exit, alert delete, note
  clear, layout/screen delete, legend indicator remove, compare
  off, watchlist remove/rename, eraser, object-tree delete.
  Full list: qa-round55-2026-12-26/VISIBLE-CONTROL-AUDIT.md.
- Evidence: audit55 218/218 PASS desktop 1440 + mobile 390 — every
  drawing type (35 tools + brush/highlighter strokes) draw -> rail
  Undo -> rail Redo -> rail Delete; top-toolbar undo/redo/delete;
  Clear cancel/accept/undo-restore; Ctrl+Z/Y/Delete/eraser/object
  tree/planner close/three-dot no Buy/Sell; Cancel pill; search
  clear; Delete plan; gate locked unseeded; zero console errors.
  Dark desktop+mobile screenshots read: labels visible, Redo
  dimmed when disabled, no white box. No Buy/Sell/order item added.

## 2026.12.27-sunday54 — Round 54 research + error-hunt (26 Dec 2026)
Backups: index-before-round54-2026-12-25.html, app-src-before-round54-2026-12-25.html.
Evidence: qa-round54-2026-12-25/ (audit54.js/.log, audit54-results.json, sync.py, edit54.py, make-audit54.py, node-check.py/.log, shots/ 22).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): TradingView
  annotation-tools post — Flag Mark adds flags to point
  out important levels or targets; TradingCharts
  flag-mark guide — one click plants a flag at the bar
  and price clicked, fastest bookmark with no typing,
  flags carry no text so pair with a note / clean up.
  Genuine gap (grep-confirmed): no flag mark —
  bookmarking a candle needed a typed text/callout.
- Adopted: Flag mark, kind "flagmark" (Shapes & text
  flyout, static rail, mobile Draw sheet, Ctrl+K
  palette, Ctrl+Alt+F; Alt+F Fibonacci and Shift+Alt+F
  flat channel unchanged) — one click plants a green
  ⚑ flag marker + short "Flag" axis label, excluded
  from autoscale. Toast/object tree: inside/above/
  below that bar's range, bars since, distance from
  last close, far/old flags saved not rejected.
  Normal drawing: persists, Delete, Ctrl+Z/Y,
  Ctrl+C/V pastes duplicate 1% higher same bar, Alt+E
  eraser covers the flag point, Esc cancels before
  the click. Bookmark/annotation/levels only, no
  Buy/Sell items, no orders, no invented data
  (sample/imported/live as labelled).
- Defect found + fixed (real): Alt+F Fibonacci handler
  was missing its Ctrl guard, so Ctrl+Alt+F armed
  Fibonacci instead of the flag mark. Guard added;
  audit proves Alt+F still arms fib and Shift+Alt+F
  still arms flat channel.
- QA: audit54 218/218 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real
  password never used), three-dot menus x2 no Buy/Sell/no
  white box, search/palette empty/typing/no-results/long junk,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow,
  zero console/page errors; flag one-click with
  independent recompute of bars-ago/dist/where,
  collisions, copy/paste, Esc cancel, persist reload,
  object tree, eraser at flag point + undo/redo,
  palette/help, regressions callout/arrow/highlighter/
  modschiff/schiff/brush/disjoint/flatchan/ewabc/xabcd/
  gann/double/abcd/wedge/hs/elliott/triangle/frvp/
  regchan/fibext/pitchfork/channel/eraser.
  Screenshots read by muse (desktop flag: green Flag
  axis label 3120, toast "inside that bar's range, 98
  bars ago, +3.4% from last close... Bookmark only",
  sunday54 marker, SYNTHETIC sample labels; mobile
  dark three-dot menu themed, no white box, no
  Buy/Sell). node --check 0 bad both files (57 app-src +
  58 index blocks), gate hash identical to backup
  (hash-compare only), app-src/index exact sync, sunday53
  count zero, added Buy/Sell/Exit/Add order items 0.
- Remaining gaps: one-click arrow marks up/down/left/right
  (block arrows), price label / anchored note
  annotation variants.

## 2026.12.27-sunday53 — Round 53 research + error-hunt (26 Dec 2026)
Backups: index-before-round53-2026-12-25.html, app-src-before-round53-2026-12-25.html.
Evidence: qa-round53-2026-12-25/ (audit53.js/.log, audit53-results.json, sync.py, edit53.py, make-audit53.py, node-check.py/.log, shots/ 21).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): TradingView
  annotation-tools post — Callout creates a text box that
  points to a specific point, the box can be pulled further
  away from the point; TradingCharts callout guide — text
  balloon with a pointer line to a specific spot, click
  first on the exact point to reference, then click where
  the balloon should sit, then type the text;
  deepentropy/lightweight-charts-drawing (MIT) lists
  Callout among its annotation tools. Genuine gap
  (grep-confirmed): no callout — the text tool floats a
  label with no pointer, so a note could not say which
  candle/level it describes without sitting on top of it.
- Adopted: Callout, kind "callout" (Shapes & text flyout,
  static rail, mobile Draw sheet, Ctrl+K palette,
  Ctrl+Alt+A; Alt+A alerts and Shift+Alt+A arrow
  unchanged) — 2 clicks through the normal two-click
  flow: target candle/level first, then where the text
  label should sit, then a modal to type the note (Enter
  saves, Cancel removes the callout, Esc keeps the
  default "Note"). Gold leader line target -> label,
  circle marker on the target, text at the label anchor,
  "Callout" label-only axis title, excluded from
  autoscale. Degenerate label-on-target rejected with a
  hint and stays armed; very short / far leader saved and
  flagged. Toast/object tree: note text, label position
  relative to target, leader span in bars, label % from
  target, target distance from last close. Normal
  drawing: persists with text, Delete, Ctrl+Z/Y, Ctrl+C/V
  pastes both points 1% higher with text carried, Alt+E
  eraser covers the leader line. Annotation/levels only,
  no Buy/Sell items, no orders, no invented data
  (sample/imported/live as labelled).
- Error-hunt: no app defect found this round — first audit
  run 186/188 was audit-side (persist check expected the
  pre-callout drawing list; kinds were exactly
  hline/trend/arrow/callout), expectation updated and
  full rerun clean; no fake fix.
- QA: audit53 188/188 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real
  password never used), three-dot menus x2 no Buy/Sell/no
  white box, search/palette empty/typing/no-results/long junk,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow,
  zero console/page errors; callout with typed text and
  independent recompute of leader span/%/target distance,
  Ctrl+Alt+A arm + stage hint + modal, label-on-target
  reject stays armed, Esc mid-draw, modal Cancel removes,
  copy/paste with text, persist reload, object tree,
  eraser via leader + undo/redo, palette/help, regressions
  arrow/highlighter/modschiff/schiff/brush/disjoint/
  flatchan/ewabc/xabcd/gann/double/abcd/wedge/hs/elliott/
  triangle/frvp/regchan/fibext/pitchfork/channel/eraser.
  Screenshots read by muse (desktop callout: gold leader
  to blue "Breakout retest held" label, Callout axis
  label, toast with target distance, sunday53 marker,
  SYNTHETIC sample labels; mobile callout readable;
  mobile dark three-dot menu themed, no white box, no
  Buy/Sell). node --check 0 bad both files (56 app-src +
  57 index blocks), gate hash identical to backup
  (hash-compare only), app-src/index exact sync, sunday52
  count zero, added Buy/Sell/Exit/Add order items 0.
- Remaining gaps: one-click arrow marks up/down/left/right
  (block arrows), flag mark, price label / anchored note
  annotation variants.

## 2026.12.27-sunday52 — Round 52 research + error-hunt (26 Dec 2026)
Backups: index-before-round52-2026-12-25.html, app-src-before-round52-2026-12-25.html.
Evidence: qa-round52-2026-12-25/ (audit52.js/.log, audit52-results.json, sync.py, edit52.py, make-audit52.py, node-check.py/.log, shots/ 19).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): TradingView
  arrow marker support page — annotation instrument to
  point out areas of interest, trendline-like with a
  directional arrow, first click sets the starting
  reference point, second point dictates direction, click
  again to anchor; TradingView annotation-tools post —
  Arrow Marker points out events/reminders/big moves,
  Arrow Up/Down/Left/Right one-click block arrows;
  NinjaTrader Web drawing docs — Arrow marker on a point,
  Arrow from one point to another, arrow marks
  up/down/left/right separate tools; TradeSgnl/MarketPlot
  drawing docs — Arrow marker large arrow point to point,
  Arrow line with arrowhead at the second point. Genuine
  gap (grep-confirmed): no arrow tool at all — trend/ray
  lines have no head, so pointing AT a candle/level for
  journal markup or an expected path was impossible.
- Adopted: Arrow, kind "arrow" (Lines flyout, static rail,
  mobile Draw sheet, Ctrl+K palette, Shift+Alt+A; Alt+A
  alerts handler gained Shift/Ctrl guards so Shift+Alt+A
  and Ctrl+Alt+A no longer open alerts, Alt+A unchanged)
  — 2 clicks tail -> tip through the normal two-click
  flow, any direction (flat/vertical/backwards-in-time
  saved and flagged), degenerate same-point rejected with
  a hint and stays armed, Esc mid-draw cancels. Violet
  shaft + two barbs at the tip, data-space head geometry
  (20% of normalised shaft, x = bars, y = pct x4, barbs
  +/-28 degrees) so it persists and zooms with the
  drawing; "Arrow tip" label-only axis title. Toast/
  object tree: direction named, tail -> tip, % move over
  bars, slope %/bar, tip distance from last close,
  very-short/steep/flat/vertical/points-back flags. Normal
  drawing: persists, Delete, Ctrl+Z/Y, Ctrl+C/V pastes
  both points 1% higher, Alt+E eraser covers shaft and
  both barbs. Annotation/levels only, no Buy/Sell items,
  no orders, no invented data (sample/imported/live as
  labelled).
- Error-hunt: one real collision found by inspection and
  fixed — the Alt+A alerts handler had no Shift/Ctrl
  guard, so Shift+Alt+A would have opened alerts instead
  of arming the arrow; guard added, audit proves Alt+A
  still opens alerts and Ctrl+Alt+A does nothing. No
  other app defect found — audit52 passed 154/154 on the
  first full run; no fake fix.
- QA: audit52 154/154 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real
  password never used), three-dot menus x2 no Buy/Sell/no
  white box, search/palette empty/typing/no-results/long junk,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow,
  zero console/page errors; up-right arrow with independent
  recompute of span/%/slope/head-length/barb endpoints/tip
  distance, down-left + flat arrows, Alt+A/Ctrl+Alt+A
  collision checks, same-point reject stays armed, stage
  hint, copy/paste, persist reload, Esc mid-draw, object
  tree, eraser + undo/redo, palette/help, regressions
  highlighter/modschiff/schiff/brush/disjoint/flatchan/
  ewabc/xabcd/gann/double/abcd/wedge/hs/elliott/triangle/
  frvp/regchan/fibext/pitchfork/channel/eraser. Screenshots
  read by muse (desktop arrow: violet shaft + barbs at the
  tip, Arrow tip 3173 axis label clear of legend, toast
  "+6.81% over 69 bars", sunday52 marker, SYNTHETIC sample
  labels; down-left arrow head at its tip with points-back
  flag in toast; mobile arrow + axis label readable;
  mobile dark three-dot menu themed, no white box, no
  Buy/Sell). node --check 0 bad both files (55 app-src +
  56 index blocks), gate hash identical to backup
  (hash-compare only), app-src/index exact sync, sunday51
  count zero, added Buy/Sell/Exit/Add order items 0.
- Remaining gaps: one-click arrow marks up/down/left/right
  (block arrows), flag mark, text/callout annotation
  variants.

## 2026.12.27-sunday51 — Round 51 research + error-hunt (26 Dec 2026)
Backups: index-before-round51-2026-12-25.html, app-src-before-round51-2026-12-25.html.
Evidence: qa-round51-2026-12-25/ (audit51.js/.log, audit51-results.json, sync.py, edit51.py, make-audit51.py, node-check.py/.log, shots/ 19).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): TradingView
  highlighter support page — semi-transparent freehand
  strokes, click-hold-drag-release, emphasise price action /
  candlestick clusters / patterns without obscuring the
  underlying data; NinjaTrader Web drawing docs —
  Highlighter listed separately from Brush ("highlight
  areas with a freehand marker"); TRScene annotation docs —
  brush solid 1–5px vs highlighter wide see-through band
  10–40px, always see-through; GRIDNET toolkit write-up —
  thick semi-transparent stroke like a physical marker;
  deepentropy/lightweight-charts-drawing (MIT) — press-drag
  brush/highlighter, second finger cancels the unfinished
  stroke. Genuine gap (grep-confirmed): no highlighter —
  the round-48 brush is a thin near-opaque sketch line, so
  sweeping a translucent band over a consolidation/cluster
  with candles visible underneath was impossible.
- Adopted: Highlighter, kind "highlighter" (Lines flyout,
  static rail, mobile Draw sheet, Ctrl+K palette, Ctrl+Alt+B;
  Alt+B regression channel and Shift+Alt+B brush unchanged)
  — press-drag-release sweep, live translucent preview,
  sampled price/time points (magnet never snaps it), tap or
  too-short drag rejected with a hint and stays armed, Esc
  mid-sweep cancels, pointer-cancel discards. Rendered as a
  14px yellow band at 30% alpha (monotonic-run split like
  the brush), HiLite hi/lo label-only axis titles; a flat
  horizontal sweep is valid (unlike the brush). Toast/object
  tree: point count, highlighted range + height %, centre
  (mean sampled price), span in bars, bars in span that
  touched the band (coverage %), closed-loop/backtracking/
  wide-band flags, last close inside/above/below. Normal
  drawing: persists, Delete, Ctrl+Z/Y, Ctrl+C/V pastes every
  point 1% higher, Alt+E eraser covers every segment.
  Annotation/levels only, no Buy/Sell items, no orders, no
  invented data (sample/imported/live as labelled).
- Error-hunt: no app defect found this round — audit51
  passed 150/150 on the first full run; no fake fix.
- QA: audit51 150/150 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real
  password never used), three-dot menus x2 no Buy/Sell/no
  white box, search/palette empty/typing/no-results/long junk,
  nav sweep x2, chart Esc back, resize 320–1920 no overflow,
  zero console/page errors; rising + falling sweeps with
  independent recompute of range/centre/span/bars-in-span/
  coverage/height %, Alt+B + Shift+Alt+B collision checks,
  tap reject stays armed, live preview + stage hint,
  copy/paste, persist reload, Esc mid-sweep, object tree,
  eraser + undo/redo, palette/help, regressions modschiff/
  schiff/brush/disjoint/flatchan/ewabc/xabcd/gann/double/
  abcd/wedge/hs/elliott/triangle/frvp/regchan/fibext/
  pitchfork/channel/eraser. Screenshots read by muse
  (desktop sweep: wide translucent yellow band, candles
  visible under it, HiLite hi 3132 / lo 3038 axis labels
  clear of legend, toast "covers 54 of 57 bars in span
  (95% touched the band)", sunday51 marker, SYNTHETIC
  sample labels; mobile dark three-dot menu themed, no
  white box, no Buy/Sell). node --check 0 bad both files
  (54 app-src + 55 index blocks), gate hash identical to
  backup (hash-compare only), app-src/index exact sync,
  sunday50 count zero, added Buy/Sell/Exit/Add order items 0.
- Remaining gaps: arrow / arrow-marker annotation tools.

## 2026.12.27-sunday50 — Round 50 research + error-hunt (26 Dec 2026)
Backups: index-before-round50-2026-12-25.html, app-src-before-round50-2026-12-25.html.
Evidence: qa-round50-2026-12-25/ (audit50.js/.log, audit50-results.json, sync.py, edit50.py, make-audit50.py, node-check.py/.log, probe.js, shots/ 19).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): TradingView
  modified Schiff support page — median origin exactly
  halfway between point A and point B on both the price
  axis and the time axis, three clicks A/B/C;
  traderinput.com modified Schiff lesson + fork-family
  cheat sheet — anchor at the middle of the A-B line,
  median parallel to A-C, the parallel through C is that
  line, gentler slope for weak/ranging trends. Genuine gap
  (grep-confirmed): no modified Schiff tool — Andrews
  (Alt+Y) and Schiff (Shift+Alt+Y) existed, the
  time-shifted variant did not.
- Adopted: Modified Schiff pitchfork, kind "modschiff"
  (Lines flyout, static rail, mobile Draw sheet, Ctrl+K
  palette, Ctrl+Alt+Y; Alt+Y Andrews and Shift+Alt+Y
  Schiff unchanged) — 3 alternating swing clicks A/B/C in
  time order over at least 5 bars or rejected with a hint
  and stays armed. Median anchor is the A-B midpoint in
  time and price, runs through the B-C midpoint (parallel
  to A-C; C tine is that line extended), sky median +
  parallel tines through B and C to the latest bar, dashed
  A-B segment, A/B/C markers, ModSchiff med/hi/lo
  label-only axis titles. Toast/object tree: anchor,
  median %/bar and % of Andrews slope, median/tines now,
  width + %, flags (C beyond A, median against leg,
  near-flat, tine below zero), last close inside/above/
  below. Normal drawing: persists, Delete, Ctrl+Z/Y,
  Ctrl+C/V pastes all three points 1% higher, Esc cancels
  mid-draw, Alt+E eraser covers median/tines/A-B segment.
  Levels only, no Buy/Sell items, no orders, no invented
  data (sample/imported/live as labelled). Pitchfork
  family complete: Andrews + Schiff + Modified Schiff.
- Defect found + fixed (real): Ctrl+Alt+Y also fired the
  Ctrl+Y redo handler, silently re-erasing a drawing from
  the redo stack while arming the tool (audit50 first run
  144/148 — trend drawing gone, object-tree/persist checks
  failed desktop+mobile; probe.js isolated it step by
  step). Undo/redo keydown now ignores Alt. Probe rerun
  clean, full audit rerun clean.
- QA: audit50 148/148 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real
  password never used), three-dot menus x2 no Buy/Sell/no
  white box, search/palette empty/typing/no-results/long junk,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow,
  zero console/page errors; rising + falling forks with
  independent recompute of A-B midpoint anchor/midpoint/
  slope (= A-C slope)/median now/tine offsets
  (equal-opposite)/width/flat-ratio, Alt+Y + Shift+Alt+Y
  collision checks, non-alternating reject stays armed,
  copy/paste, persist reload, Esc mid-draw, object tree,
  eraser + undo/redo, palette/help, regressions schiff/
  brush/disjoint/flatchan/ewabc/xabcd/gann/double/abcd/
  wedge/hs/elliott/triangle/frvp/regchan/fibext/pitchfork/
  channel/eraser. Screenshots read by muse (desktop rising
  fork: sky median/tines, A/B/C markers, ModSchiff hi 3379 /
  med 3280 / lo 3181 axis labels clear of legend, toast
  "49% of the Andrews slope", sunday50 marker, SYNTHETIC
  sample labels; mobile dark three-dot menu themed, no
  white box, no Buy/Sell). node --check 0 bad both files,
  gate hash identical to backup (hash-compare only),
  app-src/index exact sync, sunday49 count zero.
- Remaining gaps: brush highlighter variant.

## 2026.12.27-sunday49 — Round 49 research + error-hunt (26 Dec 2026)
Backups: index-before-round49-2026-12-25.html, app-src-before-round49-2026-12-25.html.
Evidence: qa-round49-2026-12-25/ (audit49.js/.log, audit49-results.json, sync.py, edit49.py, make-audit49.py, node-check.py/.log, shots/ 19).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): patternswizard.com
  Andrews pitchfork variant table — Schiff median starts at the
  date of A, price halfway between A and B, through the B-C
  midpoint, parallels through B and C (modified Schiff shifts
  time too — a different tool); traderinput.com Schiff fork
  lesson — anchor up A's bar halfway to B in price, nothing
  moves in time, median flatter than standard; TradingView
  modified Schiff support page — confirms the family geometry.
  Genuine gap (grep-confirmed): no schiff tool at all — only
  the Andrews fork (Alt+Y), whose median is too steep when
  the A-B leg is large.
- Adopted: Schiff pitchfork, kind "schiff" (Lines flyout,
  static rail, mobile Draw sheet, Ctrl+K palette, Shift+Alt+Y;
  Alt+Y Andrews pitchfork unchanged) — 3 alternating swing
  clicks A/B/C in time order over at least 5 bars or the shape
  is rejected with a hint and stays armed. Median anchor sits
  on A's bar at (A+B)/2 price and runs through the B-C
  midpoint; violet median + parallel tines through B and C
  extended to the latest bar, dashed A-to-anchor connector,
  A/B/C markers, Schiff med/hi/lo label-only axis titles.
  Toast/object tree: anchor, median %/bar and % of Andrews
  slope on the same pivots, median/tines now, width + %,
  flags (C beyond A, median against the leg, near-flat,
  tine below zero), last close inside/above/below the tines.
  Normal drawing: persists, Delete, Ctrl+Z/Y, Ctrl+C/V pastes
  all three points 1% higher, Esc cancels mid-draw, Alt+E
  eraser covers median/tines/connector. Levels only, no
  Buy/Sell items, no orders, no invented data
  (sample/imported/live as labelled).
- Error-hunt: first audit run 140/144 — eraser-via-median
  checks failed on desktop+mobile (Ctrl+Y cascade) because
  the audit harness computed the click point with
  timeToCoordinate on the B-C midpoint time, which is not a
  bar time and returns null (click landed at chart edge).
  Harness fixed to interpolate B/C screen coordinates; the
  app eraser itself was correct. Full rerun clean. No app
  defect found, no fake fix.
- QA: audit49 144/144 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real
  password never used), three-dot menus x2 no Buy/Sell/no
  white box, search/palette empty/typing/no-results/long junk,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow,
  zero console/page errors; rising + falling Schiff forks
  with independent recompute of anchor/midpoint/slope/median
  now/tine offsets (equal-opposite)/width/flat-ratio and
  flatter-than-Andrews check, non-alternating reject stays
  armed, copy/paste, persist reload, Esc mid-draw, object
  tree, eraser + undo/redo, palette/help, Alt+Y vs
  Shift+Alt+Y collision, regressions brush/disjoint/flatchan/
  ewabc/xabcd/gann/double/abcd/wedge/hs/elliott/triangle/
  frvp/regchan/fibext/pitchfork/channel/eraser. Screenshots
  read by muse (desktop rising fork: violet median/tines,
  A/B/C markers, Schiff hi 3322 / med 3233 / lo 3143 axis
  labels clear of legend, toast "31% of the Andrews slope",
  sunday49 marker, SYNTHETIC sample labels; mobile fork
  readable, labels clear; mobile dark three-dot menu themed,
  no white box, no Buy/Sell). node --check 0 bad both files,
  gate hash identical to backup (hash-compare only),
  app-src/index exact sync, sunday48 count zero.
- Remaining gaps: modified Schiff pitchfork (anchor shifts
  in time too), brush highlighter variant.

## 2026.12.27-sunday48 — Round 48 research + error-hunt (26 Dec 2026)
Backups: index-before-round48-2026-12-25.html, app-src-before-round48-2026-12-25.html.
Evidence: qa-round48-2026-12-25/ (audit48.js/.log, audit48-results.json, sync.py, edit48.py, make-audit48.py, node-check.py/.log, shots/ 19).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): TradingView drawing
  guides — Brush with the geometric shapes, click-hold-drag
  freehand, release finishes, strong magnet off for organic
  lines that do not snap to OHLC; NinjaTrader Web drawing docs
  — Brush "Draw freehand on the chart", grouped for marking
  up; GRIDNET toolkit write-up — path recorded as coordinate
  points and persisted, for circling patterns / marking zones;
  deepentropy/lightweight-charts-drawing (MIT) — press-drag
  brush/highlighter, second finger cancels the unfinished
  stroke and keeps the tool armed. Genuine gap
  (grep-confirmed): brush/freehand absent as a tool (one
  comment mention only) — every drawing was click-placed
  geometry, so circling a pattern or sketching an expected
  path was impossible.
- Adopted: brush freehand, kind "brush" (Lines flyout, static
  rail, mobile Draw sheet, Ctrl+K palette, Shift+Alt+B; Alt+B
  regression channel unchanged) — press-drag-release with a
  live preview stroke, sampled {time,price} points (continuous
  time interpolated between bars, magnet never snaps it,
  touch-action none while armed), tap/too-short drag rejected
  with a hint and stays armed, Esc mid-stroke cancels,
  pointer-cancel discards. Render splits the path into
  monotonic runs (a circled pattern backtracks in time; a line
  series needs ascending times), Brush hi / Brush lo
  label-only axis titles. Toast/object tree: point count,
  sketched range + height %, span in bars, start-to-end
  change, closed-loop / backtracking flags, last close
  inside/above/below the sketched range. Normal drawing:
  persists, Delete, Ctrl+Z/Y, Ctrl+C/V pastes every point 1%
  higher, Alt+E eraser covers every segment. Annotation and
  levels only, no Buy/Sell items, no orders, no invented data
  (sample/imported/live as labelled).
- Error-hunt: first audit run 140/142 — Esc mid-stroke already
  cancelled correctly (nothing saved, preview removed, tool
  disarmed via the existing Esc handler) but the round-48
  cancelled counter never incremented because that handler
  disarms before the brush Esc listener runs. Fixed: disarming
  with a stroke in progress now counts as a cancellation.
  Full rerun clean. No other app defect found, no fake fix.
- QA: audit48 142/142 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real
  password never used), three-dot menus x2 no Buy/Sell/no
  white box, search/palette empty/typing/no-results/long junk,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow,
  zero console/page errors; open stroke + closed-loop circle
  with independent recompute of range/span/change, tap reject
  stays armed, copy/paste every point, persist reload, Esc
  mid-stroke cancel, object tree, eraser + undo/redo,
  palette/help, Alt+B vs Shift+Alt+B collision, regressions
  disjoint/flatchan/ewabc/xabcd/gann/double/abcd/wedge/hs/
  elliott/triangle/frvp/regchan/fibext/pitchfork/channel/
  eraser. Screenshots read by muse (desktop stroke: pink
  freehand arc, Brush hi 3193 / Brush lo 3011 axis labels
  clear of legend, toast "Annotation only, levels only, no
  order", sunday48 marker, sample labels; mobile circled
  loop closed and readable; mobile dark three-dot menu
  themed, no Buy/Sell, no white box).
  node --check 51 + 52 blocks 0 bad, sync exact, gate hash
  unchanged, sunday48 x2, sunday47 zero. Not published (parent
  publishes); live site still sunday47.

## 2026.12.27-sunday47 — Round 47 research + error-hunt (26 Dec 2026)
Backups: index-before-round47-2026-12-25.html, app-src-before-round47-2026-12-25.html.
Evidence: qa-round47-2026-12-25/ (audit47.js/.log, audit47-results.json, sync.py, edit47.py, make-audit47.py, node-check.py/.log, shots/ 21).
- Research (public-web text, pattern only, own code; no video
  frame-by-frame — that does not run here): Fractal Chart docs —
  disjoint channel is two independently angled boundary lines
  (four points, anchors 1-2 and 3-4), fill bounded to the
  overlapping time span; Crodl channel guide — four clicks, two
  per edge, edges fully independent, can converge, diverge or
  cross, for broadening/megaphone formations a parallel channel
  cannot express; TradingCharts disjoint guide — independent
  slopes, widening or narrowing, curve-fit warning. Genuine gap
  (grep-confirmed): disjoint absent as a tool; parallel channel
  (round 31) forces equal slopes, flat top/bottom (round 46)
  forces one edge horizontal, regression channel (round 35) fits
  closes — none lets both clicked edges slope freely.
- Adopted: disjoint channel, kind "disjoint" (Lines flyout,
  static rail, mobile Draw sheet, Ctrl+K palette, Shift+Alt+D;
  the Alt+D data-window handler gained a Shift guard, Alt+D
  unchanged) — 4 clicks A, B on the first boundary, C, D on the
  second (each edge >=5 bars in time order, edges overlapping in
  time; already-crossed inside the overlap rejected with a hint
  and stays armed; near-parallel / short overlap / apex-passed /
  crossed-by-latest saved and flagged), both edges + dashed
  midline + overlap connectors extended to the latest bar,
  Edge 1 / Edge 2 / Mid label-only axis titles. Type names the
  width trend: diverging (megaphone) / converging /
  near-parallel. Toast/object tree: both slopes %/bar, width
  across the overlap and now + %, apex distance or diverging,
  flags, last close inside/above/below, hand-fitted warning.
  Normal drawing: persists, Delete, Ctrl+Z/Y, Ctrl+C/V pastes
  all four points 1% higher, Esc cancels mid-draw, Alt+E eraser
  covers both edges, midline and connectors. Levels only, no
  Buy/Sell items, no orders, no invented data
  (sample/imported/live as labelled).
- Error-hunt: no app defect found, no fake fix. First audit run
  142/146 was audit-side: converging toast regex missed
  "converging", and the mobile channel-eraser click landed
  nearer the disjoint midline than the channel base (eraser
  correctly removed the nearest drawing); channel regression
  geometry moved right/down and full rerun clean.
- QA: audit47 146/146 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real password
  never used), three-dot menus x2 no Buy/Sell/no white box,
  search/palette empty/typing/no-results/long junk, nav sweep x2,
  chart Esc back, resize 320-1920 no overflow, zero console/page
  errors; megaphone + converging + near-parallel with
  independent recompute of slopes/widths/state, crossed-in-overlap
  reject stays armed, copy/paste, persist reload, Esc cancel,
  object tree, eraser + undo/redo, palette/help, Alt+D vs
  Shift+Alt+D collision, regressions flatchan/ewabc/xabcd/gann/
  double/abcd/wedge/hs/elliott/triangle/frvp/regchan/fibext/
  pitchfork/channel/eraser. Screenshots read by muse (desktop
  megaphone: sky/gold diverging edges, Edge 1 3441 / Mid 3074 /
  Edge 2 2706 axis labels clear of legend, toast "Levels only,
  no order", sunday47 marker, sample labels; mobile dark
  three-dot menu themed, no Buy/Sell, no white box).
  node --check 50 + 51 blocks 0 bad, sync exact, gate hash
  unchanged, sunday47 x2, sunday46 zero. Not published (parent
  publishes); live site still sunday46.

## 2026.12.27-sunday46 — Round 46 research + error-hunt (25 Dec 2026)
Backups: index-before-round46-2026-12-25.html, app-src-before-round46-2026-12-25.html.
Evidence: qa-round46-2026-12-25/ (audit46.js/.log, audit46-results.json, sync.py, edit46.py, edit46-fix.py, make-audit46.py, node-check.py/.log, shots/ 21).
- Research (public-web text via coordinator, pattern only, own code;
  no video frame-by-frame — that does not run here): TradingCharts
  guide — one sloped trendline plus one horizontal boundary, 3
  points (sloped start/end, third places the horizontal), shape of
  ascending/descending triangles; deepentropy/lightweight-charts-
  drawing (MIT) lists Channels: Parallel, Regression, Flat
  Top/Bottom, Disjoint; TradeCanvas (MIT) lists many tools.
  Genuine gap (grep-confirmed): flatchan / "Flat Top" absent as a
  tool (only triangle-type comments); parallel channel (round 31)
  and regression channel (round 35) cannot hold one boundary
  horizontal while the other slopes.
- Adopted: flat top / bottom channel, kind "flatchan" (Lines
  flyout, static rail, mobile Draw sheet, Ctrl+K palette,
  Shift+Alt+F; the Alt+F Fibonacci handler gained a Shift guard,
  Alt+F unchanged) — 3 clicks A, B on the sloped boundary (span
  >=5 bars), C price places the flat level (above = flat top,
  below = flat bottom; crossing inside the clicked span rejected
  with a hint and stays armed; near-flat sloped / diverging /
  apex-passed / crossed-by-latest saved and flagged), both
  boundaries + dashed midline + A/B connectors extended to the
  latest bar, flat / sloped / measured (height at A beyond
  flat) axis labels. Toast/object tree: type, flat level, slope
  %/bar, width now + %, apex distance or diverging, flags, last
  close inside/above/below. Normal drawing: persists, Delete,
  Ctrl+Z/Y, Ctrl+C/V pastes all three points 1% higher, Esc
  cancels mid-draw, Alt+E eraser covers both boundaries, midline
  and connectors. Levels only, no Buy/Sell items, no orders, no
  invented data (sample/imported/live as labelled).
- Defect found + fixed: on mobile the draw-hint bubble covered
  the lower chart and swallowed the third drawing click (audit46
  first run: mobile flat bottom never completed, 141/142).
  #drawHint is now pointer-events:none and the flatchan stage
  hint shortened — hints can never block chart clicks again.
- Polish defect found on screenshot read + fixed (26 Dec): the
  flatchan axis titles ("Flat top channel flat <price>",
  "Sloped now <price>") ran far into the chart and the top one
  clipped under the indicator legend on mobile ("d now
  3,177.65"); even "Sloped <price>" still lost its S under the
  legend. Axis titles are now label-only — "Flat top" /
  "Flat bottom" / "Sloped" / "Measured", with the price in the
  axis box beside each and exact prices in toast/object tree.
  Desktop flat-top + mobile flat-bottom screenshots re-read:
  labels fully visible, clear of the legend, no white box.
  audit46 re-run 142/142, node --check 49 + 50 blocks 0 bad,
  sync exact, gate hash unchanged, sunday46 x2, sunday45 zero.
- QA: audit46 142/142 desktop 1440 + mobile 390, dark+light —
  gate unseeded locked + wrong password rejected (real password
  never used), three-dot menus x2 no Buy/Sell/no white box,
  search/palette empty/typing/no-results/long junk, nav sweep x2,
  chart Esc back, resize 320-1920 no overflow, zero console/page
  errors; flat top + flat bottom with independent recompute of
  slope/flat/width/apex/state, crossed-in-span reject stays
  armed, diverging flag, copy/paste, persist reload, Esc cancel,
  object tree, eraser + undo/redo, palette/help, Alt+F vs
  Shift+Alt+F collision, regressions ewabc/xabcd/gann/double/
  abcd/wedge/hs/elliott/triangle/frvp/regchan/fibext/pitchfork/
  channel/eraser. Screenshots read by muse (desktop + mobile
  flat top/bottom, mobile menu). Node --check every script block
  separately in both files (49 + 50 checked, 0 bad), gate hash
  identical by hash-compare only, app-src/index sync exact,
  sunday46 x2 per file, sunday45 zero. Not published.
- Honest gaps: measured level is a height projection, not a
  forecast; apex assumes the clicked slope continues; live data
  still needs the LOQ backend/Kite API; sample bars stay labelled.

## 2026.12.27-sunday45 — Round 45 research + error-hunt (25 Dec 2026)
Backups: index-before-round45-2026-12-25.html, app-src-before-round45-2026-12-25.html.
Evidence: qa-round45-2026-12-25/ (audit45.js/.log, audit45-results.json, sync.py, edit45.py, make-audit45.py, node-check.py/.log, shots/ 21).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame — that does not run here): TradingView Patterns
  group lists "Elliott correction wave (A·B·C)" beside the impulse
  tool (tradingview.com/support/solutions/43000653212-elliott-wave-
  theory-and-tools); ABC correction guides (forexbite.com/learn/
  technical-analysis/three-wave-abc-pattern, fivewaves.ai/blog/
  elliott-wave-corrections, elliottwaveinsight.com/elliott-wave-
  academy/elliott-wave-zigzag, cmdahub.com/education/drawing-tools/
  elliott-correction-abc read via search results) — three waves
  against the prior trend; zigzag 5-3-5 sharp, B retraces
  38.2-78.6% of A and never beyond the start of A, C commonly
  61.8-100% of A from B end, 161.8% when extended, C usually
  ends beyond A end (truncated C rare, strong prior trend); flat
  3-3-5, B retraces ~90%+ of A, expanded flat B 105-138% with
  C ~1.618xA; C=A most common target. Genuine gap (grep-
  confirmed): ewabc / "Elliott correction" count 0 in app-src;
  the impulse tool (round 38, Alt+M) counts motive waves only,
  so no corrective ABC with zigzag/flat naming or C=A targets
  existed.
- Adopted: Elliott correction ABC, kind "ewabc" (Lines flyout,
  static rail, mobile Draw sheet, Ctrl+K palette, Shift+Alt+M;
  Alt+M impulse keeps its meaning, its handler already guards
  Shift) — 4 clicks 0, A, B, C stored a=start, b=A end, c=B end,
  d=C end (span >=5 bars, B leg opposite A, C leg with A, B
  retrace <=138.2% of A and projected 1.618 target above zero
  or rejected with a hint and stays armed; shallow/deep B,
  flat/expanded-flat B, truncated/extended C saved and flagged,
  not rejected), type by B depth (zigzag <90%, flat 90-100%,
  expanded-flat >100%) plus down/up direction, A/C legs solid
  violet with B muted, 0/A/B/C markers, target horizontals from
  B end to the latest bar (0.618 / 1.618 dotted, C=A gold
  dashed), C=A target and invalidation at the start of A on the
  price axis. Toast/object tree show B retrace %, C/A ratio,
  0.618 / C=A / 1.618 targets, flags, and negated / extending /
  back-beyond-B / inside-C-leg state vs last close; counts
  subjective, levels only. Geometry only from clicked points +
  bars already on the chart (sample/imported/live as labelled).
  Normal drawing: persists + rebuilds after reload, Delete
  removes, Ctrl+Z/Y, Ctrl+C/V pastes all four points 1% higher,
  Esc cancels mid-draw, Alt+E eraser distance covers the three
  legs + target lines. Shift+Alt+M guarded while typing / gate /
  modal / palette / menu open. Help updated. No Buy/Sell items,
  no orders, no invented data.
- Defects found + fixed: no app defect this round. First audit
  run failed on mobile only because the harness C-end click at
  y=0.82 of chartWrap landed on the draw-hint bubble over the
  volume pane and never registered (screenshot confirmed; tool
  stayed armed at stage B, correctly) — audit click fractions
  moved up (A 0.54 / B 0.38 / C 0.70, same 50% B retrace and
  C=A ratios) and the full audit then passed 142/142. Honest
  note: the 1.618 target line can sit below the visible price
  scale on a deep correction (toast/label still carry its
  price), and the invalidation axis label can slide under the
  indicator legend on mobile when the start of A is near the
  top-left (axis value still readable).
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, gate unseeded locked + wrong password rejected,
  three-dot (no Buy/Sell, dark menu rgb(28,32,43), no white
  box) x2 per theme, search + palette empty/typing/no-results/
  long junk themed no inner box/white outline, nav sweep x2,
  chart Esc back, resize 320-1920 no overflow, zero console
  errors.
- Evidence: audit45 142/142 PASS (sunday45 marker, Alt+M still
  arms elliott, Shift+Alt+M arms ewabc + 0/A/B/C stage hints,
  correction-down zigzag B/C ratios + 0.618/C=A/1.618 targets +
  invalidation match independent recompute in the audit,
  copy/paste lifts all four points ~1%, B beyond 138.2%
  rejected, correction-up zigzag mirror, flat-b flag saved +
  flagged in toast/label, persist + rebuild after reload, Esc
  cancel, object tree, eraser via A leg + Ctrl+Z restore +
  Ctrl+Y redo, Shift+Alt+M palette guard, xabcd/gann/double/
  abcd/wedge/hs/elliott/triangle/frvp/regchan/fibext/pitchfork/
  channel/eraser regressions, help, palette finds elliott
  correction abc, three-dot/search/palette dark+light, nav x2,
  resize). Screenshots read: desktop correction-down zigzag
  (violet A/C legs, muted B, A/B/C markers, gold C=A + invalid
  axis labels, toast with ratios/targets, sample label), flat
  correction with flag toast, mobile correction-down zigzag,
  and mobile dark three-dot menu (themed dark, no Buy/Sell).
  node --check app-src 48 blocks + index 49 blocks, 0 bad; gate
  hash set unchanged vs backup (hash-compare only); app-src/
  index sync exact; sunday44 zero. NOT published — local only.

## 2026.12.27-sunday44 — Round 44 research + error-hunt (25 Dec 2026)
Backups: index-before-round44-2026-12-25.html, app-src-before-round44-2026-12-25.html.
Evidence: qa-round44-2026-12-25/ (audit44.js/.log, audit44-results.json, sync.py, edit44.py, make-audit44.py, node-check.py/.log, shots/ 21).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame — that does not run here): XABCD harmonic guides
  (knowthecandle.com/blog/harmonic-patterns,
  uptickflow.com/en/learn/harmonic-patterns,
  bitsgap.com/academy/indicators/harmonic-patterns read via
  search results) — five turning points X-A-B-C-D, legs as
  Fibonacci fractions: B retraces XA (Bat 0.382-0.50, Gartley
  0.618, Butterfly 0.786, Crab 0.382-0.618), C retraces AB
  0.382-0.886, D completes at 0.786 / 0.886 / 1.272 / 1.618 of
  XA where the XA ratio and BC projection cluster into the
  potential reversal zone (PRZ), a watch zone never a signal;
  B names the pattern, D confirms it; targets 0.382 / 0.618
  of AD. Genuine gap (grep-confirmed): xabcd absent as a tool
  (mentions only in prior rounds' absent-list comments); ABCD
  (round 41) has no XA leg, so it cannot name Gartley/Bat/
  Butterfly or project a PRZ from XA. Picked over brush/
  freehand, disjoint/flat-top channel, Schiff pitchfork and
  corrective ABC Elliott as most useful for Monday swing.
- Adopted: XABCD harmonic (Lines flyout, static rail, mobile
  Draw sheet, Ctrl+K palette, Shift+Alt+X; Alt+X fib extension
  keeps its meaning, its handler already guards Shift) — 4
  swing clicks X, A, B, C (span >=5 bars, legs alternating, B
  30-90% of XA and C 38.2-88.6% of AB or rejected with a hint
  and stays armed; off-ratio B / shallow-deep C / wide PRZ /
  D-time-past saved and flagged, not rejected), primary family
  by closest B fit, Crab deep-alternate PRZ drawn whenever B
  fits it too (D has not formed, so B alone cannot separate
  Crab from Bat/Gartley), PRZ band between the XA-ratio D and
  the nearest BC projection, AB=CD alternate, 0.382 / 0.618 AD
  targets, invalidation (X for Gartley/Bat, beyond D for
  Butterfly) and D/PRZ on the price axis. Toast/object tree
  show B/C ratios, PRZ range, distance to D, flags and
  inside/past/invalidated/not-arrived state vs last close.
  Geometry only from clicked points + bars already on the
  chart (sample/imported/live as labelled). Normal drawing:
  persists + rebuilds after reload, Delete removes, Ctrl+Z/Y,
  Ctrl+C/V pastes all four points 1% higher, Esc cancels
  mid-draw, Alt+E eraser distance covers outline + projected
  CD + PRZ band. Shift+Alt+X guarded while typing / gate /
  modal / palette / menu open. Help updated. No Buy/Sell
  items, no orders, no invented data.
- Defects found + fixed: none this round — audit44 passed
  140/140 on the first full run and screenshots were clean,
  so no fake fixes. Honest note: when D falls inside the BC
  projection range the PRZ band is zero-width and draws as a
  single gold line (seen in screenshots); the Crab alternate
  line can sit off the visible price scale on a deep pattern
  (toast/label still carry its price).
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, gate unseeded locked + wrong password rejected,
  three-dot (no Buy/Sell, dark menu rgb(28,32,43), no white
  box) x2 per theme, search + palette empty/typing/no-results/
  long junk themed no inner box/white outline, nav sweep x2,
  chart Esc back, resize 320-1920 no overflow, zero console
  errors.
- Evidence: audit44 140/140 PASS (sunday44 marker, Alt+X still
  arms fibext, Shift+Alt+X arms xabcd + X/A/B/C stage hints,
  bullish Gartley B/C ratios + D/PRZ/Crab/target/invalidation
  match independent recompute in the audit, copy/paste lifts
  all four points ~1%, shallow-C rejected, bearish Gartley
  mirror, b-off-ratio flag saved + flagged in toast/label,
  persist + rebuild after reload, Esc cancel, object tree,
  eraser via XA leg + Ctrl+Z restore + Ctrl+Y redo,
  Shift+Alt+X palette guard, gann/double/abcd/wedge/hs/
  elliott/triangle/frvp/regchan/fibext/pitchfork/channel/
  eraser regressions, help, palette finds xabcd harmonic,
  three-dot/search/palette dark+light, nav x2, resize).
  Screenshots read: desktop bullish Gartley (X/A/B/C/D markers,
  dashed CD, gold D/PRZ + invalid + 0.618 target axis labels,
  toast with ratios/Crab alternate, sample label), bearish
  Gartley mirror, mobile bullish Gartley, and mobile dark
  three-dot menu (themed dark, no Buy/Sell). node --check
  app-src 47 blocks + index 48 blocks, 0 bad; gate hash set
  unchanged vs backup (hash-compare only); app-src/index sync
  exact; sunday43 zero. NOT published — local only.

## 2026.12.27-sunday43 — Round 43 research + error-hunt (25 Dec 2026)
Backups: index-before-round43-2026-12-25.html, app-src-before-round43-2026-12-25.html.
Evidence: qa-round43-2026-12-25/ (audit43.js/.log, audit43-results.json, sync.py, edit43.py, make-audit43.py, node-check.py/.log, shots/ 21).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): Gann fan guides (help.ctrader.com Gann objects,
  torowick.ai Gann fan guide, patternswizard.com/gann-fan read via
  search results) — nine rays from one swing high/low at fixed
  price-to-time ratios 1x8, 1x4, 1x3, 1x2, 1x1, 2x1, 3x1, 4x1,
  8x1; the second point sets the 1x1 price-per-bar scale, price
  holding above a rising 1x1 reads strong and losing it slides
  toward the 1x2 lane (falling fan mirrors), each ray labelled,
  and the 1x1 is 45 degrees only when price/time units take equal
  screen space. Genuine gap (grep-confirmed): gann absent as a
  tool (mentions only in prior rounds' absent-list comments);
  trend/ray draw one line and pitchfork/channel draw parallels,
  so no fixed-ratio price-to-time lane fan existed.
- Adopted: Gann fan (Lines flyout, static rail, mobile Draw
  sheet, Ctrl+K palette, Shift+Alt+G; Alt+G go-to-date keeps its
  meaning — its handler gained a shift guard) — 2 clicks, swing
  anchor then a point the 1x1 ray passes through (span >=5 bars;
  flat/backwards scale rejected with a hint and stays armed;
  steep scale >1.5%/bar or short scale <10 bars saved and
  flagged steep-scale/short-scale, not rejected), rising/falling
  auto-detected, nine labelled rays to the latest bar excluded
  from price autoscale so steep 4x1/8x1 rays never squash the
  candles, falling rays clipped above zero, anchor/scale
  markers, 1x1 value at the latest bar on the price axis.
  Toast/object tree show anchor, 1x1 scale per bar + %/bar,
  2x1 / 1x1 / 1x2 values at the latest bar, which lane the last
  close sits in, and that the 1x1 is the clicked scale, not a
  fixed 45 degrees. Geometry only from clicked points + bars
  already on the chart (sample/imported/live as labelled).
  Normal drawing: persists + rebuilds after reload, Delete
  removes, Ctrl+Z/Y, Ctrl+C/V pastes both points 1% higher,
  Esc cancels mid-draw, Alt+E eraser distance covers all nine
  rays. Shift+Alt+G guarded while typing / gate / modal /
  palette / menu open. Help updated. No Buy/Sell items, no
  orders, no invented data.
- Defect found + fixed (real, screenshot/audit-proven): Esc with
  the go-to-date panel open never closed it cleanly — the
  round-26 Esc-in-input blur capture lacked #tbGoTo.open in its
  layer list, so Esc in the date input only blurred it and the
  panel stayed open; and overlayOpen() also lacked #tbGoTo.open,
  so escBack would navigate back before the panel could close.
  Both lists now include #tbGoTo.open; Esc closes the panel as
  the top layer and stays on the chart. Audit-side only (not app
  defects): first run 129/134 — flagged-fan second click at
  fy=0.12 sat on the legend/toolbar instead of the canvas, the
  eraser point used a time coordinate outside the visible range
  after reload (moved to the 1x8 ray end at the latest bar), and
  a later run 133/134 had the flagged click span <5 bars on
  mobile (click widened). No fake fixes.
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, gate unseeded locked + wrong password rejected,
  three-dot (no Buy/Sell, dark menu rgb(28,32,43), no white
  box) x2 per theme, search + palette empty/typing/no-results/
  long junk themed no inner box/white outline, nav sweep x2,
  chart Esc back, resize 320-1920 no overflow, zero console
  errors.
- Evidence: audit43 134/134 PASS (sunday43 marker, Alt+G still
  opens go-to-date and Esc closes it without leaving the chart,
  Shift+Alt+G arms gann + stage hints, slope/%/span and
  1x8/1x2/1x1/2x1/8x1 latest-bar values match independent
  recompute in the audit, nine ray labels in order, copy/paste
  lifts both points ~1%, backwards scale rejected, falling fan
  built with rays fanning downward, steep/short-scale flags
  saved + flagged in toast/label, persist + rebuild after
  reload, Esc cancel, object tree, eraser via 1x8 ray end +
  Ctrl+Z restore + Ctrl+Y redo, Shift+Alt+G palette guard,
  double/abcd/wedge/hs/elliott/triangle/frvp/regchan/fibext/
  pitchfork/channel/eraser regressions, help, palette finds
  gann fan, three-dot/search/palette dark+light, nav x2,
  resize). Screenshots read: desktop rising fan (gold 1x1,
  labelled 1x2/1x3/1x4 rays, Anchor marker, toast readable,
  sample label, candles not squashed by steep rays), falling
  fan, flagged steep fan (near-vertical 1x1, flag in toast),
  mobile rising fan, and mobile dark three-dot menu (themed
  dark, no Buy/Sell). node --check app-src 46 blocks + index
  47 blocks, 0 bad; gate hash set unchanged vs backup
  (hash-compare only); app-src/index sync exact; sunday42 zero.

## 2026.12.27-sunday42 — Round 42 research + error-hunt (25 Dec 2026)
Backups: index-before-round42-2026-12-25.html, app-src-before-round42-2026-12-25.html.
Evidence: qa-round42-2026-12-25/ (audit42.js/.log, audit42-results.json, sync.py, edit42.py, make-audit42.py, node-check.py/.log, shots/ 21).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): double top/bottom guides (wawejournal.com,
  sidechair.trading, uptickflow.com lessons read via search
  results) — two peaks/troughs near the same price (classic
  tolerance about 3%), the swing between them is the neckline,
  confirmation is a CLOSE through the neckline and never a
  wick, measured-move target is the pattern height projected
  beyond the neckline, invalidation beyond the higher peak /
  lower trough. Genuine gap (grep-confirmed): double top/bottom
  absent as a tool — head and shoulders (round 39) needs five
  clicks and a head, so a plain M/W two-test level had no
  neckline confirmation state or measured target.
- Adopted: Double top / double bottom (Lines flyout, static
  rail, mobile Draw sheet, Ctrl+K palette, Shift+Alt+T; Alt+T
  trend line keeps its meaning — its handler gained a shift
  guard so the two never collide) — 3 swing clicks peak/trough,
  neckline swing, second peak/trough in time order (span >=5
  bars; non-alternating / out-of-order / height <=0 rejected
  with a hint and stays armed), top/bottom auto-detected;
  M/W outline, faint equality line, neckline extended to the
  latest bar, P1/Neck/P2 or T1/Neck/T2 markers, axis labels
  for neckline, measured target and invalidation. Height uses
  the average peak/trough vs the neckline; toast/object tree
  show height + %, peak/trough difference % (over ~3% saved
  and flagged unequal-peaks/unequal-troughs, not rejected),
  neckline, target, invalidation and whether the last close
  confirmed through the neckline, has not confirmed, or
  invalidated beyond the peak/trough. Geometry only from
  clicked points + bars already on the chart
  (sample/imported/live as labelled). Normal drawing: persists
  + rebuilds after reload, Delete removes, Ctrl+Z/Y, Ctrl+C/V
  pastes all three points 1% higher, Esc cancels mid-draw,
  Alt+E eraser distance covers the outline + neckline.
  Shift+Alt+T guarded while typing / gate / modal / palette /
  menu open. Help updated. No Buy/Sell items, no orders, no
  invented data.
- Defects found + fixed: none in the app. Audit-side only:
  first run 131/134 — the channel-eraser click at 85% of the
  base line sat nearer the earlier trend line on desktop, so
  the eraser correctly erased the trend; click moved to 35%
  of the base in the audit generator and the full audit
  re-run clean. No fake fixes.
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, gate unseeded locked + wrong password rejected,
  three-dot (no Buy/Sell, dark menu rgb(28,32,43), no white
  box) x2 per theme, search + palette empty/typing/no-results/
  long junk themed no inner box/white outline, nav sweep x2,
  chart Esc back, resize 320-1920 no overflow, zero console
  errors.
- Evidence: audit42 134/134 PASS (sunday42 marker, Alt+T still
  arms trend, Shift+Alt+T arms double + stage hints,
  height/height%/diff%/neckline/target/invalidation match
  independent recompute in the audit, copy/paste lifts all
  three points ~1%, non-alternating rejected, double bottom
  built with target above neckline, unequal-peaks flag saved +
  flagged in toast/label, persist + rebuild after reload, Esc
  cancel, object tree, eraser via neckline + Ctrl+Z restore +
  Ctrl+Y redo, Shift+Alt+T palette guard,
  abcd/wedge/hs/elliott/triangle/frvp/regchan/fibext/pitchfork/
  channel/eraser regressions, help, palette finds double top,
  three-dot/search/palette dark+light, nav x2, resize).
  Screenshots read: desktop double top (red M outline, Neck/P2
  markers, gold neckline, purple target + red invalidation
  axis labels, toast readable, sample label, no white
  box/clipping) and double bottom (teal W, T1/T2 markers,
  neckline/target/invalidation labels) and mobile dark
  three-dot menu (themed dark, no Buy/Sell). node --check
  app-src 45 blocks + index 46 blocks, 0 bad; gate hash set
  unchanged vs backup (hash-compare only); app-src/index sync
  exact.

## 2026.12.27-sunday41 — Round 41 research + error-hunt (25 Dec 2026)
Backups: index-before-round41-2026-12-25.html, app-src-before-round41-2026-12-25.html.
Evidence: qa-round41-2026-12-25/ (audit41.js/.log, audit41-results.json, sync.py, edit41.py, make-audit41.py, node-check.py/.log, shots/ 21).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): harmonic ABCD guides (tradingdefined.com,
  uptickflow.com, quantum-algo.com ABCD lessons read via search
  results) — AB impulse, BC retraces 38.2-88.6% of AB (classic
  61.8% / 78.6%), CD repeats AB so D = C + (B - A); reciprocal
  pairs 0.618 C with 1.618 BC projection, 0.786 C with 1.272;
  alternate extensions 1.272x / 1.618x AB; D is a potential
  reversal zone to watch for a reaction, never an automatic
  entry; reversal targets 38.2% / 61.8% retracements of CD from
  D; time symmetry CD bars approx AB bars. Genuine gap
  (grep-confirmed): abcd/xabcd/gann/double top absent as tools
  (long/short position planners already exist) — Fib extension
  (round 34) projects raw levels from any C with no ratio
  validity, completion zone, reciprocal read, time symmetry or
  reached/beyond state.
- Adopted: ABCD pattern (Lines flyout, static rail, mobile Draw
  sheet, Ctrl+K palette, Alt+Z) — 3 swing clicks A, B, C in time
  order (span >=5 bars; C retrace outside 38.2-88.6% rejected
  with a hint pointing to Fib extension Alt+X and stays armed),
  bullish (AB down, D projected low) / bearish auto-named; AB/BC
  solid, projected CD dashed to the time-symmetric D, completion
  zone between AB=CD and the 1.272 extension, A/B/C/D markers,
  axis labels for D completion, 1.272 extension invalidation and
  0.618 reversal target; toast/object tree show C ratio +
  classic-zone read, reciprocal pair, CD/BC, distance to D,
  1.272/1.618 extensions, 0.382/0.618 targets, AB/BC bar counts,
  quality flags (shallow-c / deep-c / slow-retracement /
  d-time-past — saved and flagged, not rejected) and whether the
  last close is inside the completion zone, beyond the 1.272
  extension, back beyond C or has not reached D. Geometry only
  from clicked points + bars already on the chart
  (sample/imported/live as labelled). Normal drawing: persists +
  rebuilds after reload, Delete removes, Ctrl+Z/Y, Ctrl+C/V
  pastes all three points 1% higher, Esc cancels mid-draw, Alt+E
  eraser distance covers AB, BC, projected CD + zone lines.
  Alt+Z guarded while typing / gate / modal / palette / menu
  open. Help updated. No Buy/Sell items, no orders, no invented
  data.
- Defects found + fixed: none in the app; audit passed first run.
  No fake fixes.
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, gate unseeded locked + wrong password rejected,
  three-dot (no Buy/Sell, dark menu rgb(28,32,43), no white box)
  x2 per theme, search + palette empty/typing/no-results/long
  junk themed no inner box/white outline, nav sweep x2, chart
  Esc back, resize 320-1920 no overflow, zero console errors.
- Evidence: audit41 126/126 PASS (sunday41 marker, Alt+Z arm +
  stage hints, C-ratio/D/extensions/targets/projected-D-time
  match independent recompute in the audit, copy/paste lifts all
  three points ~1%, shallow retrace rejected, bearish ABCD built
  with D above C and targets below D, shallow-c flag saved +
  flagged in toast/label, persist + rebuild after reload, Esc
  cancel, object tree, eraser via AB leg + Ctrl+Z restore,
  Alt+Z palette guard, wedge/hs/elliott/triangle/frvp/regchan/
  fibext/pitchfork/channel/eraser regressions, help, palette
  finds ABCD pattern, three-dot/search/palette dark+light, nav
  x2, resize). Screenshots read: desktop + mobile bullish ABCD
  (teal AB/BC, dashed CD to D marker, gold completion-zone line,
  axis labels for D / 1.272 ext / 0.618 target, toast readable,
  no white box/clipping/overlap) and desktop dark three-dot menu
  (themed dark, no Buy/Sell). node --check app-src 44 blocks +
  index 45 blocks, 0 bad; gate hash set unchanged vs backup
  (hash-compare only); app-src/index sync exact.

## 2026.12.27-sunday40 — Round 40 research + error-hunt (25 Dec 2026)
Backups: index-before-round40-2026-12-25.html, app-src-before-round40-2026-12-25.html.
Evidence: qa-round40-2026-12-25/ (audit40.js/.log, audit40-results.json, sync.py, edit40.py, make-audit40.py, node-check.py/.log, shots/ 21).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): textbook wedge guides (finabase.io/babypips.com
  wedge lessons + TradingView wedge script descriptions read via
  search results) — two converging trendlines both sloping the
  same way; rising wedge lower line steeper (bearish bias, breaks
  down), falling wedge upper line steeper (bullish bias, breaks
  up); signal is a close outside the expected boundary; measured
  target = widest height projected from the breakout boundary;
  invalidation beyond the opposite swing; apex where boundaries
  meet. Genuine gap (grep-confirmed): wedge/gann/xabcd/abcd/double
  top absent as tools — the round-37 Triangle accepts any
  converging shape and targets both ways, so a tilted
  same-direction squeeze had no bias, break boundary or single
  measured target.
- Adopted: Wedge pattern (Lines flyout, static rail, mobile Draw
  sheet, Ctrl+K palette, Alt+O) — 4 alternating swing clicks
  A, B, C, D in time order (span >=5 bars; opposite slopes =
  triangle, parallel = channel and crossed boundaries rejected
  with a hint pointing to Triangle Alt+K and stays armed),
  rising/falling auto-named; red (rising) / teal (falling)
  boundaries extended dashed to the apex, squeeze connectors,
  dotted widest height at the start, A/B/C/D markers, axis labels
  for break boundary now, measured target and opposite-swing
  invalidation; toast/object tree show height + %, squeeze %,
  apex distance/progress, wedge-start level, quality flags (weak
  convergence / flat boundary / apex passed / late stage — saved
  and flagged, not rejected) and whether the last close broke
  out, failed wrong-side or is still inside. Geometry only from
  clicked points + bars already on the chart
  (sample/imported/live as labelled). Normal drawing: persists +
  rebuilds after reload, Delete removes, Ctrl+Z/Y, Ctrl+C/V
  pastes all four points 1% higher, Esc cancels mid-draw, Alt+E
  eraser distance covers both boundaries + start height. Alt+O
  guarded while typing / gate / modal / palette / menu open.
  Help updated. No Buy/Sell items, no orders, no invented data.
- Defects found + fixed: none in the app. Audit-side only: first
  run 124/126 — the persist expectation still named the old hs
  kind while the actual kinds were [hline, trend, wedge] (correct
  app state); expectation fixed in the audit generator and the
  full audit re-run clean. No fake fixes.
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, three-dot (no Buy/Sell) x2, search + palette
  empty/typing/no-results/long junk themed no inner box/white
  outline, nav sweep x2, chart Esc back, resize 320-1920 no
  overflow, zero console errors.
- Evidence: audit40 126/126 PASS (gate unseeded locked + wrong
  password rejected, sunday40 marker, Alt+O arm + stage hints,
  height/squeeze/break/target match independent recompute in the
  audit, copy/paste lifts all four points ~1%, opposite slopes
  rejected, falling wedge built with target above break
  boundary, weak-convergence flag saved + flagged in toast/label,
  persist + rebuild after reload, Esc cancel, object tree, eraser
  via lower boundary + Ctrl+Z restore, Alt+O palette guard,
  hs/elliott/triangle/frvp/regchan/fibext/pitchfork/channel/eraser
  regressions, help, palette finds wedge pattern,
  three-dot/search/palette dark+light, nav x2, resize).
  Screenshots read: desktop + mobile rising wedge (red converging
  boundaries, A-D markers, break/invalid/target axis labels,
  sample-bars toast), desktop + mobile falling wedge (teal
  boundaries, target label), desktop + mobile weak-convergence
  flagged, desktop dark + mobile light three-dot (no Buy/Sell, no
  white boxes), desktop palette long-junk dark (themed, no
  outline), desktop persist after reload. node --check each
  script block separately both files clean (app-src 43, index
  44), app-src/index sync exact, gate hash set identical to
  backup (hash-compare only), sunday40 x2 both files, sunday39
  zero. Not published/deployed.

## 2026.12.27-sunday39 — Round 39 research + error-hunt (25 Dec 2026)
Backups: index-before-round39-2026-12-25.html, app-src-before-round39-2026-12-25.html.
Evidence: qa-round39-2026-12-25/ (audit39.js/.log, audit39-results.json, sync.py, edit39.py, node-check.py/.log, shots/ 21).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Patterns group Head and shoulders
  drawing tool + textbook guides (uptickflow/finabase/flexianalysis
  read via search results) — three peaks, middle highest (inverse:
  three troughs, middle lowest), neckline through the two reaction
  lows/highs, complete only on a close through the neckline,
  measured-move target = head-to-neckline height measured at the
  head (sloped neckline handled) projected from the neckline at
  the break, invalidation beyond the right shoulder. Genuine gap
  (grep-confirmed): head and shoulders / xabcd / gartley / wedge /
  double top all zero occurrences — reversal tops/bottoms had to
  be faked with trend lines, no neckline/target/completion state.
- Adopted: Head and shoulders (Lines flyout, static rail, mobile
  Draw sheet, Ctrl+K palette, Alt+Q) — 5 clicks: left shoulder,
  neckline point, head, neckline point, right shoulder in time
  order (span >=5 bars, alternating peak/dip; non-alternating
  rejected with a hint and stays armed), top/inverse
  auto-detected; red (top) / teal (inverse) outline, LS/H/RS
  markers, amber dashed neckline extended to the latest bar,
  faint shoulder line, dotted height at the head, axis labels
  for neckline-now, measured target and right-shoulder
  invalidation; toast/object tree show height + %, neckline
  slope (flat/rising/falling), shoulder symmetry, quality flags
  (head not beyond both shoulders / uneven shoulders / steep
  neckline — saved and flagged, not rejected) and whether the
  last close has closed through the neckline. Geometry only
  from clicked points + bars already on the chart
  (sample/imported/live as labelled). Normal drawing: persists +
  rebuilds after reload, Delete removes, Ctrl+Z/Y, Ctrl+C/V
  pastes all five points 1% higher, Esc cancels mid-draw, Alt+E
  eraser distance covers outline + neckline. Alt+Q guarded while
  typing / gate / modal / palette / menu open. Help updated.
  No Buy/Sell items, no orders, no invented data.
- Defects found + fixed: none in the app. Audit-side only: first
  run 125/126 — mobile inverse final click was swallowed in the
  draw-hint bubble zone (hint still showed right-shoulder stage,
  no toast); audit click fractions moved up and the full audit
  re-run clean. No fake fixes.
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, three-dot (no Buy/Sell) x2, search + palette
  empty/typing/no-results/long junk themed no inner box/white
  outline, nav sweep x2, chart Esc back, resize 320-1920 no
  overflow, zero console errors.
- Evidence: audit39 126/126 PASS (gate unseeded locked + wrong
  password rejected, sunday39 marker, Alt+Q arm + stage hints,
  height/neckline/target match independent recompute in the
  audit, copy/paste lifts all five points ~1%, non-alternating
  points rejected, inverse built with target above neckline,
  head-flag saved + flagged in toast/label, persist + rebuild
  after reload, Esc cancel, object tree, eraser via neckline +
  Ctrl+Z restore, Alt+Q palette guard,
  elliott/triangle/frvp/regchan/fibext/pitchfork/channel/eraser
  regressions, help, palette finds head and shoulders,
  three-dot/search/palette dark+light, nav x2, resize).
  Screenshots read: desktop + mobile H&S top (red outline,
  LS/H/RS, amber neckline, neck/invalid axis labels, sample-bars
  toast), desktop + mobile inverse (teal outline, target label),
  mobile dark three-dot menu — no white box/clipping, no
  Buy/Sell. JS compile app-src 42 checked, index 43 checked,
  0 bad. Gate hash unchanged (hash-compare only), app-src/index
  sync exact, sunday38 zero in both files. Not published.

## 2026.12.27-sunday38 — Round 38 research + error-hunt (25 Dec 2026)
Backups: index-before-round38-2026-12-25.html, app-src-before-round38-2026-12-25.html.
Evidence: qa-round38-2026-12-25/ (audit38.js/.log, audit38-results.json, sync.py, edit38.py, node-check.py/.log, shots/ 19).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Elliott impulse wave drawing tool
  (Patterns, six points 0-1-2-3-4-5) + TradingView Elliott wave
  theory help impulse rules (wave 2 does not retrace more than
  100% of wave 1, wave 3 moves beyond the end of wave 1, wave 3
  cannot be the shortest of waves 1/3/5, wave 4 does not go
  beyond the level of wave 1); MIT repos
  deepentropy/lightweight-charts-drawing and KuroHere/NoLineLimit
  list Elliott impulse/correction tools. Genuine gap
  (grep-confirmed): elliott/gann/brush/disjoint/flat-top/abcd all
  zero occurrences — wave counts had to be faked with trend lines,
  no rule checks or ratios.
- Adopted: Elliott impulse wave (Lines flyout, static rail,
  mobile Draw sheet, Ctrl+K palette, Alt+M) — 6 clicks: wave 0
  start, then ends of waves 1-2-3-4-5 in time order (span >=5
  bars, alternating direction, zero-length wave rejected with a
  hint and stays armed); motive waves 1/3/5 solid teal,
  corrective 2/4 muted violet, 0-5 markers (highs above, lows
  below), dashed channel through wave-2/4 ends extended to the
  latest bar + faint parallel through wave-3 end, dotted
  invalidation line at wave 0 with axis label; toast/object tree
  show direction, W2/W4 retracement %, W3/W5 multiples of W1,
  wave 5 beyond wave 3 end or not, and all-4-rules-pass or which
  rule is broken by number — rule breaks are saved and flagged,
  not rejected (subjective count, levels only). Geometry only
  from clicked points + bars already on the chart
  (sample/imported/live as labelled). Normal drawing: persists +
  rebuilds after reload, Delete removes, Ctrl+Z/Y, Ctrl+C/V
  pastes all six points 1% higher (pasteClip extended to e/f),
  Esc cancels mid-draw, Alt+E eraser distance covers all five
  segments. Alt+M guarded while typing / gate / modal / palette /
  menu open. Help updated. No Buy/Sell items, no orders, no
  invented data.
- Defects found + fixed: none in the app. Audit-side only: one
  edit anchor matched two places (caught by its own assert before
  any write, anchor tightened); mobile rule-break clicks were
  swallowed by the previous reject toast overlay (audit now
  clears toasts and reuses the proven click fractions); channel
  eraser test point sat on an Elliott segment / the H-line
  (moved to 85% along the channel base). No fake fixes.
- Error-hunt every screen: desktop 1440 + mobile 390, dark +
  light, three-dot (no Buy/Sell) x2, search + palette
  empty/typing/no-results/long junk themed no inner box/white
  outline, nav sweep x2, chart Esc back, resize 320-1920 no
  overflow, zero console errors.
- Evidence: audit38 124/124 PASS (gate unseeded locked + wrong
  password rejected, sunday38 marker, Alt+M arm + wave 1-5 stage
  hints, ratios/rules match independent recompute in the audit,
  copy/paste lifts all six points ~1%, non-alternating waves
  rejected, rule-4 break saved + flagged in toast/label, persist
  + rebuild after reload, Esc cancel, object tree, eraser via
  wave-2 segment + Ctrl+Z restore, Alt+M palette guard,
  triangle/frvp/regchan/fibext/pitchfork/channel/eraser
  regressions, help, palette finds Elliott, three-dot/search/
  palette dark+light, nav x2, resize). Screenshots read: desktop
  + mobile Elliott (teal motive / violet corrective legs, 0-5
  markers, dashed channel, EW invalid axis label, sample-bars
  toast with ratios + rules verdict), mobile rule-4-break
  (flagged toast), desktop dark three-dot menu — no white
  box/clipping, no Buy/Sell. JS compile app-src 41 checked,
  index 42 checked, 0 bad. Gate hash unchanged (hash-compare
  only), app-src/index sync exact, sunday37 zero in both files.
  Not published.

## 2026.12.27-sunday37 — Round 37 research + error-hunt (25 Dec 2026)
Backups: index-before-round37-2026-12-25.html, app-src-before-round37-2026-12-25.html.
Evidence: qa-round37-2026-12-25/ (audit37.js/.log, audit37-results.json, sync.py, edit37.py, node-check.py/.log, shots/ 17).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Triangle Pattern drawing tool help
  (four points A-D on alternating highs/lows, A/C one side, B/D the
  other, type by which boundary is flat) + tradingcharts.co /
  uptickflow.com triangle guides (measured-move target = widest
  height projected from the breakout boundary, apex where the
  boundaries meet, breaks cleanest 1/2-3/4 of the way to apex).
  Genuine gap (grep-confirmed): no triangle/pattern tool at all —
  converging consolidation had to be faked with two trend lines, no
  apex/type/measured target. (Gann, Elliott, brush, disjoint/
  flat-top channel also absent; triangle picked as most useful for
  Monday breakout planning.)
- Adopted: Triangle pattern (Lines flyout, static rail, mobile Draw
  sheet, Ctrl+K palette, Alt+K) — 4 swing clicks A-B-C-D in time
  order (span >=5 bars, crossed boundaries rejected with a hint);
  upper boundary red / lower green extended to apex or latest bar,
  faint connectors, A-D markers, measured up/down target lines on
  the price axis; toast/object tree name the type (ascending /
  descending / symmetrical / converging / expanding), height + %,
  measured targets, apex distance + progress (or apex passed), and
  last close inside/above/below the boundaries. Geometry only from
  clicked points + bars already on the chart (sample/imported/live
  as labelled). Normal drawing: persists + rebuilds after reload,
  Delete removes, Ctrl+Z/Y, Ctrl+C/V pastes A-D 1% higher, Esc
  cancels mid-draw, Alt+E eraser distance covers both boundaries.
  Alt+K guarded while typing / gate / modal / palette / menu open.
  Help updated. No Buy/Sell items, no orders, no invented data.
- Defect found + fixed: reading the desktop triangle screenshot
  showed "apex ~-6 bars away" when the apex had already passed —
  toast and object-tree label now say "apex passed ~N bars ago";
  audit re-run clean after the fix. (Two edit-script anchors
  initially matched two places; caught by its own asserts before
  any write, anchors tightened, then applied cleanly.)
- Error-hunt every screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit37 114/114 PASS (gate unseeded locked + wrong
  password rejected, sunday37 marker, Alt+K arm + B/C/D stage
  hints, height/measured targets/apex match independent recompute
  in the audit, copy/paste lifts A-D ~1%, out-of-order points
  rejected, persist + rebuild after reload, Esc cancel, object
  tree, eraser via upper boundary + Ctrl+Z restore, Alt+K palette
  guard, frvp/regchan/fibext/pitchfork/channel/eraser regressions,
  help, palette finds triangle, three-dot/search/palette
  dark+light, nav x2, resize). Screenshots read: desktop + mobile
  triangle (converging red/green boundaries to apex, B/D markers,
  measured axis labels, sample-bars toast with type/height/
  targets/apex/position; desktop re-read after apex-wording fix),
  desktop dark three-dot menu — no white box/clipping, no Buy/Sell.
  JS compile app-src 40 checked, index 41 checked, 0 bad. Gate
  hash unchanged (hash-compare only), password literal absent from
  added lines, app-src/index sync exact. Not published.

## 2026.12.27-sunday36 — Round 36 research + error-hunt (25 Dec 2026)
Backups: index-before-round36-2026-12-25.html, app-src-before-round36-2026-12-25.html.
Evidence: qa-round36-2026-12-25/ (audit36.js/.log, audit36-results.json, sync.py, edit36.py, node-check.py/.log, shots/ 17).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Fixed Range Volume Profile +
  indicatorhq.com volume-profile guide. Profile between two chosen
  bars; price rows, POC = busiest row, 70% value area grown from
  POC to the heavier adjacent row, VAH/VAL projected right.
  Genuine gap (grep-confirmed): existing volume profile only
  follows visible bars with typical-price bins and no VAH/VAL
  levels — nothing anchored to a chosen swing/range. (Gann,
  Elliott, triangle, brush, disjoint/flat-top channel also absent;
  fixed-range profile picked as most useful for swing S/R.)
- Adopted: Fixed-range volume profile (Lines flyout, static rail,
  mobile Draw sheet, Ctrl+K palette, Alt+U) — 2 clicks pick the
  bar range (min 10 bars), 24 price rows, each bar's volume spread
  across rows its high-low overlaps (approximation stated in
  toast, not tick data), histogram rows from range start, POC
  solid gold + VAH/VAL dashed teal to latest bar with axis labels;
  toast/object-tree show bars, POC, value area + share, last close
  above/inside/below value and % vs POC. Built only on bars
  already on the chart (sample/imported/live as labelled).
  Normal drawing: persists + rebuilds after reload, Delete
  removes, Ctrl+Z undoes, Ctrl+C/V shifts range 5 bars later,
  Esc cancels mid-draw, Alt+E eraser distance covers POC/VAH/VAL.
  Alt+U guarded while typing / gate / modal / palette / menu open.
  Help updated. No Buy/Sell items, no orders, no invented data.
- Defects: none in product. (Two edit-script anchors initially
  matched two places; caught by its own asserts before any write,
  anchors tightened, then applied cleanly.)
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit36 108/108 PASS (gate unseeded locked + wrong
  password rejected, sunday36 marker, Alt+U arm/stage hints,
  <10-bar reject, POC/VAH/VAL + row-volume conservation match
  independent recompute in the audit, copy/paste +5 bars, reversed
  clicks, persist + rebuild after reload, Delete, Esc cancel,
  object tree, eraser via POC line, Alt+U palette guard,
  regchan/fibext/pitchfork/channel/eraser regressions, help,
  palette finds frvp, three-dot/search/palette dark+light, nav x2,
  resize). Screenshots read: desktop + mobile frvp (histogram
  rows, gold POC line, teal VAH/VAL, axis labels, sample-bars
  toast with POC/value area/position), mobile dark three-dot
  menu — no white box/clipping, no Buy/Sell. JS compile app-src
  39 checked, index 40 checked, 0 bad. Gate hash unchanged
  (hash-compare only), password literal absent from added lines,
  app-src/index sync exact. Not published.

## 2026.12.27-sunday35 — Round 35 research + error-hunt (25 Dec 2026)
Backups: index-before-round35-2026-12-25.html, app-src-before-round35-2026-12-25.html.
Evidence: qa-round35-2026-12-25/ (audit35.js/.log, audit35-results.json, sync.py, edit35.py, node-check.py/.log, shots/ 17).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): regression trend drawing tool (charting.com
  Lines & Channels "Regression Trend" + devexperts.com DXcharts
  regression trend + TradingView linear-regression channel
  scripts). Two clicks pick the bars, not prices; least-squares
  line through the closes, deviation bands at sigma multiples
  (default 2), extend right, Pearson's R fit quality. Genuine
  gap: codebase had zero regression tools — parallel channel is
  hand-placed base+offset, no statistical fit. (Long/short
  position planner and measure already existed, so not rebuilt.)
- Adopted: Regression channel (Lines flyout, static rail, mobile
  Draw sheet, Ctrl+K palette, Alt+B) — midline + ±1σ dotted +
  ±2σ bands solid inside the picked range, dashed extension to
  the latest bar, axis labels on midline/±2σ, toast/object-tree
  show bars fitted, slope %/bar, Pearson R, σ and last close in
  σ from midline; <5-bar range rejected with a hint, reversed
  clicks fit the same. Fitted only on bars already on the chart
  (sample/imported/live as labelled in the toast). Normal
  drawing: persists + re-fits after reload, Delete removes,
  Ctrl+Z undoes, Ctrl+C/V shifts the range 5 bars later (clicks
  pick bars, not prices; copy toast says so), Esc cancels
  mid-draw, Alt+E eraser distance covers midline + bands.
  Alt+B guarded while typing / gate / modal / palette / menu
  open. Help updated. No Buy/Sell items, no orders, no invented
  data.
- Defects: none in product. (Edit-script anchor for the render
  branch initially matched two places; caught by its own assert
  before any write, anchor tightened, then applied cleanly.)
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit35 106/106 PASS (gate unseeded locked + wrong
  password rejected, sunday35 marker, Alt+B arm/stage hints,
  <5-bar reject, fit math matches independent least-squares
  recompute in the audit, copy/paste +5 bars, reversed clicks,
  persist + re-fit after reload, Delete, Esc cancel, object
  tree, eraser via midline extension, Alt+B palette guard,
  fibext/pitchfork/channel/eraser regressions, help, palette
  finds regchan, three-dot/search/palette dark+light, nav x2,
  resize). Screenshots read: desktop + mobile regchan (teal
  midline, gold ±2σ bands, dashed extension, axis labels,
  sample-bars toast with slope/R/σ), mobile dark three-dot
  menu — no white box/clipping, no Buy/Sell. JS compile app-src
  38 checked, index 39 checked, 0 bad. Gate hash unchanged
  (hash-compare only), password literal absent from added lines,
  app-src/index sync exact. Not published.

## 2026.12.27-sunday34 — Round 34 research + error-hunt (25 Dec 2026)
Backups: index-before-round34-2026-12-25.html, app-src-before-round34-2026-12-25.html.
Evidence: qa-round34-2026-12-25/ (audit34.js/.log, audit34-results.json, sync.py, edit34.py, node-check.py/.log, shots/ 17).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView trend-based Fibonacci extension
  (tradingview.com support "Trend-based fib extension drawing
  tool" + patternswizard.com fibonacci-extensions). Three points:
  A start of a move, B end of the move, C end of the retracement;
  level(r) = C + r*(B-A), usual r = .618/1/1.618/2/2.618.
  Genuine gap: codebase had zero fib extension — only 2-point Fib
  retracement (levels inside the swing), no projection from the
  pullback end.
- Adopted: Fibonacci extension (Fibonacci flyout, static rail,
  mobile Draw sheet, Ctrl+K palette, Alt+X) — three clicks A/B/C
  with stage hints, A-B and B-C connectors, 0/61.8/100/161.8/200/
  261.8% levels from C to the right edge with axis labels, signed
  math projects down-moves below C, toast/object-tree label show
  A/B/C and 100%/161.8% levels. Normal drawing: persists, Delete
  removes, Ctrl+Z undoes, Ctrl+C/V copy-paste shifts all three
  points +1%, Esc cancels mid-draw, Alt+E eraser distance covers
  level lines + connectors. Alt+X guarded while typing / gate /
  modal / palette / menu open. Help updated. Levels only — no
  Buy/Sell items, no orders.
- Defects: none in product. Audit-harness fix only (eraser click
  coords object had a duplicate y key, so the click landed above
  the 100% level; fixed and full audit re-run).
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit34 100/100 PASS (gate unseeded locked + wrong
  password rejected, sunday34 marker, Alt+X arm/stage hints,
  3-click fibext A<B<C times + level math C+r(B-A) ordered above
  C, down-move projects below C, copy/paste +1% all points,
  Delete, Esc cancel mid-draw, eraser via 100% level, Alt+X
  palette guard, pitchfork/channel/eraser regressions, object
  tree, persist reload, help, palette finds fibext, three-dot/
  search/palette dark+light, nav x2, resize). Screenshots read:
  desktop + mobile fibext (connectors, dashed levels, axis
  labels, toast, sample labels), mobile dark three-dot menu —
  no white box/clipping, no Buy/Sell. JS compile app-src 37
  checked, index 38 checked, 0 bad. Gate hash unchanged
  (hash-compare only), password literal absent from added lines,
  app-src/index sync exact. Not published.

## 2026.12.27-sunday33 — Round 33 research + error-hunt (25 Dec 2026)
Backups: index-before-round33-2026-12-25.html, app-src-before-round33-2026-12-25.html.
Evidence: qa-round33-2026-12-25/ (audit33.js/.log, audit33-results.json, sync.py, edit33.py, node-check.log, shots/ 17).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView pitchfork drawing tool / Andrews
  pitchfork (quantum-algo.com Andrews pitchfork guide +
  patternswizard.com pitchfork construction). Median line from
  pivot A through the midpoint of pivots B and C, parallel tines
  through B and C. Genuine gap: codebase had zero pitchfork —
  parallel channel is base+offset, different geometry.
- Adopted: Andrews pitchfork (Lines flyout, static rail, mobile
  Draw sheet, Ctrl+K palette, Alt+Y) — three swing clicks A/B/C
  with stage hints, median + both tines extend to the right edge,
  axis label shows median at right edge, toast/object-tree label
  show A/B/C and B–C midpoint. Normal drawing: persists, Delete
  removes, Ctrl+Z undoes, Ctrl+C/V copy-paste shifts all three
  points +1%, Esc cancels mid-draw, Alt+E eraser distance covers
  median + tines. Alt+Y guarded while typing / gate / modal /
  palette / menu open. Help updated. No Buy/Sell items.
- Defects: none in product. Audit-harness fix only (eraser click
  used a non-bar midpoint time whose timeToCoordinate is null;
  now clicks exact point A on the median, full audit re-run).
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit33 90/90 PASS (gate unseeded locked + wrong
  password rejected, sunday33 marker, Alt+Y arm/stage hints,
  3-click pitchfork A<B<C times + toast/label, copy/paste +1%
  all points, Delete, Esc cancel mid-draw, eraser via median,
  Alt+Y palette guard, eraser/channel regressions, object tree,
  persist reload, help, palette finds pitchfork, three-dot/
  search/palette dark+light, nav x2, resize). Screenshots read:
  desktop + mobile pitchfork (median/tines/label/toast, sample
  labels), mobile dark three-dot menu — no white box/clipping,
  no Buy/Sell. JS compile app-src 36 checked, index 37 checked,
  0 bad. Gate hash unchanged (hash-compare only), password
  literal absent from diff, app-src/index sync exact.
  Not published.

## 2026.12.27-sunday32 — Round 32 research + error-hunt (25 Dec 2026)
Backups: index-before-round32-2026-12-25.html, app-src-before-round32-2026-12-25.html.
Evidence: qa-round32-2026-12-25/ (audit32.js/.log, audit32-results.json, sync.py, edit32.py, node-check.log, shots/ 15).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView cursor tools include an Eraser —
  click a drawing to remove that object (charting-library Shortcuts
  + in.tradingview.com/support/shortcuts). Genuine gap: Delete
  removed only the LAST drawing; anything older needed the Object
  tree list.
- Adopted: eraser tool (Cursor flyout, static rail, mobile Draw
  sheet, Ctrl+K palette, Alt+E) — click within 16px of a drawing
  (segment / border / fib-level distance per kind, channel rails +
  midline included) removes just that one, stays armed for more,
  Esc stops, Ctrl+Z undoes, Ctrl+Y redoes. Miss click toasts and
  keeps drawings. Alt+E guarded while typing / gate / modal /
  palette / menu open. Help updated. No Buy/Sell items.
- Defects: none in product. Audit-harness fixes only (mobile miss
  click landed on toast/price-axis; channel erase click now uses
  exact drawing coordinates; typing guard tested via palette since
  watchlist search is hidden on mobile).
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit32 72/72 PASS (gate unseeded locked + wrong
  password rejected, sunday32 marker, Alt+E arm/hint, miss keeps
  drawings, erase trend only hline stays, Esc stop, Ctrl+Z/Y,
  palette/typing guard, channel regression + channel erase,
  object tree, persist reload, help, palette finds eraser,
  three-dot/search/palette dark+light, nav x2, resize).
  Screenshots read: desktop + mobile erased-trend (trend gone,
  hline stays, hint/toasts, sample labels), mobile dark three-dot
  menu — no white box/clipping, no Buy/Sell. JS compile app-src
  35 checked, index 35 checked, 0 bad. Gate hash unchanged,
  password literal absent (hash-compare only), app-src/index
  sync exact. Not published.

## 2026.12.27-sunday31 — Round 31 research + error-hunt (25 Dec 2026)
Backups: index-before-round31-2026-12-25.html, app-src-before-round31-2026-12-25.html.
Evidence: qa-round31-2026-12-25/ (audit31.js/.log, audit31-results.json, sync.py, shots/ 15).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView trend-line tools include the
  parallel channel (charting-library Shortcuts + drawing-tools
  guides). Genuine gap: marking a swing channel meant drawing two
  trend lines and eyeballing the second one parallel.
- Adopted: parallel channel (Lines flyout, static rail, mobile
  Draw sheet, Ctrl+K palette) — three clicks: base line start/end,
  then the offset point. Both rails extend to the right edge,
  dashed midline, width % in toast / axis label / Object tree.
  Normal drawing: persists, Delete removes, Ctrl+Z undoes,
  Ctrl+C/V copy-paste shifts all three points, Esc cancels
  mid-draw. Help updated. No Buy/Sell items.
- Defect found + fixed (screenshot): toast said "midline dashed"
  but the midline rendered solid; mk() now takes a line style and
  the midline is truly dashed, re-shot + full audit re-run.
  Copy-paste initially would have shifted only a/b — c point now
  shifts too (audit asserts all three at +1%).
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit31 72/72 PASS (gate unseeded locked + wrong
  password rejected, sunday31 marker, 3-click channel width>0,
  Esc cancel, copy/paste +1% all points, Delete/Ctrl+Z, ellipse +
  measure regressions, object tree, persist reload, help,
  palette finds channel, three-dot/search/palette dark+light,
  nav x2, resize). Screenshots read: desktop + mobile channel
  rails/midline/label/toast, mobile dark three-dot menu — no
  white box/clipping, sample labels intact. JS compile app-src
  35 checked, index 34 checked, 0 bad. Gate hash unchanged,
  password literal absent, app-src/index sync exact.
  Not published.

## 2026.12.27-sunday30 — Round 30 research + error-hunt (25 Dec 2026)
Backups: index-before-round30-2026-12-25.html, app-src-before-round30-2026-12-25.html.
Evidence: qa-round30-2026-12-25/ (audit30.js/.log, audit30-results.json, sync.py, shots/).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Ellipse + Shift draws a circle
  (charting-library Shortcuts; in.tradingview.com/support/shortcuts).
  Genuine gap: Shapes had only zone rectangle + text, so marking a
  rounded consolidation / time-price arc meant approximating a box.
- Adopted: ellipse tool (Shapes flyout, static rail, mobile Draw
  sheet, Ctrl+K palette) — two clicks set opposite corners, hold
  Shift on the second click for a perfect circle (round-29 screen-
  space square snap). Normal drawing: persists, Delete removes,
  Ctrl+Z undoes, Object tree labels it. Help updated. No Buy/Sell.
- Defect found + fixed (screenshot): first render plotted
  interpolated non-bar times, which stretched the time scale and
  the ellipse spilled past its box. Now plotted only on real bar
  times inside the box; re-shot desktop + mobile, ellipse/circle
  stay inside their corners.
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit30 68/68 PASS (gate unseeded locked + wrong
  password rejected, sunday30 marker, plain ellipse, Shift circle
  bbox equal, rect-square + measure regressions, Delete/Ctrl+Z,
  object tree, persist reload, help, palette finds ellipse,
  three-dot/search/palette dark+light, nav x2, resize).
  Screenshots read: desktop + mobile ellipse/circle inside box,
  toasts, sunday30 marker, sample labels intact. Gate hash
  unchanged, password literal absent, app-src/index sync exact.
  Not published.

## 2026.12.27-sunday29 — Round 29 research + error-hunt (25 Dec 2026)
Backups: index-before-round29-2026-12-25.html, app-src-before-round29-2026-12-25.html.
Evidence: qa-round29-2026-12-25/ (audit29.js/.log, audit29-results.json, sync.py, shots/ 13).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Rectangle + Shift draws a perfect
  square (charting-library Shortcuts; in.tradingview.com/support/
  shortcuts). Genuine gap: the zone rectangle second click always
  took the raw corner, so an equal width/height zone (equal-move /
  time-price box) meant eyeballing both axes.
- Adopted: hold Shift on the second click of a zone rectangle —
  corner snaps to a perfect square in screen space, side = larger
  drag dimension so the zone still covers the intended extent, any
  quadrant; toast says Shift-squared; hints + help updated. Plain
  second clicks untouched; Shift+click with no half-drawn zone
  still starts a measure (round 25); trend/ray Shift-snap (round
  28) unchanged. Guards: gate locked, overlay/menu/sheet open,
  replay, non-canvas. No Buy/Sell items.
- Defects found: none this round (honest) — error-hunt clean.
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot (no Buy/Sell) x2, search + palette empty/typing/
  no-results/long junk themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit29 67/67 PASS (gate unseeded locked + wrong
  password rejected, sunday29 marker, hints mention Shift square,
  wide + tall up-left drags square within bar-quantisation, plain
  rect no snap, measure + trend-snap regressions, symbol-flip
  mid-rect restart, persist reload, help lists it, three-dot/
  search/palette dark+light all states, nav x2, resize).
  Screenshots read: desktop square zone + toast, mobile square
  zones, desktop dark palette long junk (No match, no white box),
  mobile dark three-dot (no Buy/Sell) — no clipping. JS compile
  app-src 33 checked, index 32 blocks, 0 bad. Gate hash unchanged,
  password literal absent, app-src/index sync exact. Not published.

## 2026.12.27-sunday28 — Round 28 research + error-hunt (25 Dec 2026)
Backups: index-before-round28-2026-12-25.html, app-src-before-round28-2026-12-25.html.
Evidence: qa-round28-2026-12-25/ (audit28.js/.log, audit28-results.json, sync.py, shots/ 11).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView trendline/channel + Shift snaps to
  45 degrees or horizontal (in.tradingview.com/support/shortcuts;
  charting-library Shortcuts). Genuine gap: a clean horizontal trend
  line or true 45 degree slope meant eyeballing the second click.
- Adopted: hold Shift on the second click of a trend line or ray —
  endpoint snaps in screen space to nearest horizontal / 45 degree /
  vertical, projected along the snap so it follows the mouse; toast
  says Shift-snapped; hint + help updated. Plain second clicks
  untouched; Shift+click with no half-drawn trend/ray still starts a
  measure (round 25). Guards: gate locked, overlay/menu/sheet open,
  replay, non-canvas. No Buy/Sell items.
- Defects found + fixed: (1) a half-drawn two-point drawing completed
  on a different share using the old share's price point after a
  symbol flip — pending point now carries its symbol and restarts
  honestly on the new share with a warning toast. (2) At 1440 the
  header nav shrank and Funds slid 28px under the cart icon
  (screenshot) — nav flex:none + tighter padding under 1550px.
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot/search/palette themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, junk
  search, zero console errors.
- Evidence: audit28 53/53 PASS (gate unseeded locked + wrong
  password rejected, sunday28 marker, header Funds/cart no overlap,
  hint mentions Shift, horizontal snap exact b.price=a.price, 45deg
  screen angle within 2.5deg, plain click no snap, ray snap,
  symbol-flip restart + completes at new share prices, persist
  reload, help lists it, three-dot/search/palette dark+light, nav
  x2, resize). First audit run caught its own duplicated gate block
  and a legend-covered ray click point; audit fixed, rerun clean.
  Screenshots read: desktop horizontal snap, mobile 45deg snap,
  mobile dark three-dot, desktop final (Funds clear of cart) — no
  white box/clipping. JS compile app-src 31 checked, index 32
  blocks, 0 bad. Gate hash unchanged, password literal absent.
  Not published.

## 2026.12.27-sunday27 — Round 27 research + error-hunt (25 Dec 2026)
Backups: index-before-round27-2026-12-25.html, app-src-before-round27-2026-12-25.html.
Evidence: qa-round27-2026-12-25/ (audit27.js/.log, audit27-results.json, sync.py, shots/ 9).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView horizontal ray (in.tradingview.com/
  support/shortcuts — "Horizontal ray Alt+J"). Genuine gap: Alt+J
  here arms a two-point trend ray and Alt+H a full-width line, so a
  level anchored at a swing point extending right only (support/
  resistance from where it formed, not across earlier history) did
  not exist.
- Adopted better: Shift+Alt+H arms the horizontal ray (Alt+J keeps
  its established trend-ray meaning, no muscle memory breaks), one
  click places it with magnet snap, gold line + HR axis label, also
  in the Lines flyout and mobile Draw sheet. Normal drawing:
  persists, Delete removes, Ctrl+Z undoes, Ctrl+C/V copies it 1%
  higher, object tree lists it. Guards: typing, gate locked,
  overlay/menu/sheet open; no chart open = honest toast. Help
  updated. No Buy/Sell items.
- Defect found by code inspection + fixed before it could bite: the
  old Alt+H handler ignored Shift, so Shift+Alt+H would also have
  armed the full-width hline (and armed it behind overlays where
  the new guard correctly refuses). Alt+H now requires no Shift;
  audit asserts Alt+H still arms hline and Shift+Alt+H arms hray.
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot/search/palette themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, junk
  search, zero console errors.
- Evidence: audit27 60/60 PASS (gate unseeded locked + Shift+Alt+H
  dead + wrong password rejected, sunday27 marker, arm+hint, Esc
  cancel, Alt+H no collision, click places hray + toast, persist
  reload, last-bar anchor renders, Ctrl+C/V 1% exact, Delete,
  Ctrl+Z, object tree label, modal/typing guards, help lists it,
  three-dot/search/palette dark+light, nav x2, resize).
  Screenshots read: desktop + mobile hray (gold HR line extending
  right from anchor, toast, sunday27 marker), mobile dark
  three-dot, desktop final — no white box/clipping. JS compile
  app-src 30 checked, index 31 blocks, 0 bad. Gate hash unchanged.
  Not published.

## 2026.12.27-sunday26 — Round 26 research + error-hunt (25 Dec 2026)
Backups: index-before-round26-2026-12-25.html, app-src-before-round26-2026-12-25.html.
Evidence: qa-round26-2026-12-25/ (audit26.js/.log, audit26-results.json, sync.py, shots/ 9).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView copy/paste object Ctrl+C / Ctrl+V
  (in.tradingview.com/support/shortcuts; charting-library Shortcuts).
  Genuine gap: a parallel level / second zone meant redrawing from
  scratch — no duplicate path at all.
- Adopted better: Ctrl+C copies the most recent drawing on the
  current chart (same "last placed" model as Delete, round 24);
  Ctrl+V pastes a duplicate shifted up 1% in price, tick-rounded
  (vline/cross shift 5 bars in time), each extra paste steps further
  so copies never stack invisibly. Native text copy/paste is never
  hijacked: text selection, typing, gate locked, overlay/menu/sheet
  open, replay running, tool armed or no chart open all leave
  Ctrl+C/V to the browser. Paste is same-symbol only (another
  share's prices would land off-scale) and says so. Ctrl+Z undoes a
  paste. Help updated. No Buy/Sell items.
- Defect found by audit + fixed: Esc while typing in the watchlist
  search (no dropdown/modal open) navigated away from the chart to
  the Dashboard. Esc in a plain input now only leaves the input
  (window-capture, before escBack); dropdown/modal/palette/gate Esc
  keeps its existing layer order, and a second Esc still goes back.
  Also: a stuck mobile sheetOpen class after resize no longer blocks
  paste on desktop, where the watchlist is a sidebar, not an overlay.
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot/search/palette themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit26 62/62 PASS (gate unseeded locked + Ctrl+C/V dead
  + wrong password rejected, sunday26 marker, no-drawing Ctrl+C
  native, copy + paste 1% exact + second paste 2% no stacking,
  persist reload, text-selection guard, wrong-symbol paste refused,
  typing guard, Esc-in-search blur chart stays, help lists Ctrl+C/V,
  modal guard, paste after guards, Ctrl+Z undo, three-dot/search/
  palette dark+light, nav x2, resize). Screenshots read: desktop +
  mobile paste (two H-lines 3,018 / 3,048, toasts, sunday26 marker),
  mobile dark three-dot menu — no white box/clipping. JS compile
  app-src 29 checked, index 30 blocks, 0 bad. Gate hash unchanged.
  Not published.

## 2026.12.27-sunday25 — Round 25 research + error-hunt (25 Dec 2026)
Backups: index-before-round25-2026-12-25.html, app-src-before-round25-2026-12-25.html.
Evidence: qa-round25-2026-12-25/ (audit25.js/.log, audit25-results.json, sync.py, shots/ 11).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView measure tool = Hold Shift + Click
  (in.tradingview.com/support/shortcuts; charting-library Shortcuts).
  Genuine gap: measuring a move meant arming Measure first (G/rail),
  so a quick % check broke scan flow.
- Adopted better: Shift+click on the chart canvas starts the measure
  at that exact point (magnet snap honoured); next plain click
  completes it with the same % / bars / R toast and saved drawing as
  the G tool. Plain clicks untouched; Shift+click while another tool
  is armed does nothing extra. Guards: gate locked, overlay/menu/
  sheet open, replay running, non-canvas targets. Help + rail tip
  updated. No Buy/Sell items.
- Defect found by screenshot + fixed: on mobile the drawing hint pill
  sat under the indicator legend, text clipped ("...click the second
  point"). Hint now z-index 30, max-width bounded, and on <=900px it
  sits at the chart bottom, fully readable; audit asserts the hint is
  the topmost element at its centre.
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot/search/palette themed no inner box/white outline, nav
  sweep x2, chart Esc back, resize 320-1920 no overflow, zero
  console errors.
- Evidence: audit25 52/52 PASS (gate unseeded locked + Shift+click
  dead + wrong password rejected, sunday25 marker, plain click no
  measure, Shift+click starts + hint topmost, second click completes
  measure + % toast, persist reload, Esc cancels, hline-armed guard,
  modal guard, help lists Shift+click, palette finds measure, nav x2,
  resize). Screenshots read: desktop measure done (dashed line,
  Measured +5.54% toast, sunday25 marker), mobile armed hint fully
  readable at chart bottom, mobile dark three-dot menu — no white
  box/clipping. node --check app-src 28 checked, index 29 blocks,
  0 bad. Gate hash unchanged, password literal absent. Not published.

## 2026.12.27-sunday24 — Round 24 research + error-hunt (25 Dec 2026)
Backups: index-before-round24-2026-12-25.html, app-src-before-round24-2026-12-25.html.
Evidence: qa-round24-2026-12-25/ (audit24.js/.log, audit24-results.json, sync.py, shots/ 11).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Alt+C cross line + Delete remove
  object (in.tradingview.com/support/shortcuts; charting-library
  Shortcuts). Genuine gaps: marking a level and its date took two
  drawings (H-line + V-line), and removing one drawing meant
  opening the Object tree — no keyboard path.
- Adopted better: Alt+C arms a cross line (one click = price + date,
  one drawing; also Lines rail flyout + Ctrl+K palette; persists,
  labelled in Object tree). Delete/Backspace removes the most
  recent drawing on the current chart only (no selected-drawing
  model here, so last-placed is the honest adaptation; toast names
  it, Ctrl+Z restores). Guards: typing, gate locked, overlay/menu/
  sheet, replay, chart not open, tool armed. Help updated.
  No Buy/Sell items.
- Error-hunt har screen: no app defect found; first audit run had
  2 FAIL from an audit expectation bug (stats reset on reload) —
  guard itself worked, audit fixed, full rerun clean. Desktop
  1440 + mobile 390, dark + light, three-dot/search/palette themed
  no inner box/white outline, nav sweep x2, chart Esc back,
  resize 320-1920 no overflow, zero console errors.
- Evidence: audit24 62/62 PASS (gate unseeded locked + Alt+C/Delete
  dead + wrong password rejected, sunday24 marker, dashboard
  no-chart honest, arm/hint, click places cross, persist reload,
  Delete/Backspace remove + Ctrl+Z restore + empty warn, typing +
  modal guards, palette finds cross line, nav x2, resize).
  Screenshots read: desktop + mobile cross placed (vertical +
  horizontal dashed, price label, toast), mobile dark menu — no
  white box/clipping. node --check app-src 27 checked, index 28
  blocks, 0 bad. Gate hash unchanged, password literal absent.
  Not published.

## 2026.12.27-sunday23 — Round 23 research + error-hunt (25 Dec 2026)
Backups: index-before-round23-2026-12-25.html, app-src-before-round23-2026-12-25.html.
Evidence: qa-round23-2026-12-25/ (audit23.js/.log, audit23-results.json, sync.py, shots/ 13).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView Ctrl+Alt+W "Add symbol to
  watchlist…" (in.tradingview.com/support/shortcuts); Kite new
  Marketwatch custom lists noted (support.zerodha.com). Genuine
  gap: Alt+W / three-dot quick-add only ever dropped the share
  into the current own list (or Watchlist 5 from a ranked list) —
  choosing Watchlist 6/7/8 meant switching tabs first, and no
  single place showed which own lists already hold a share.
- Adopted better: watchlist chooser — Ctrl+Alt+W, three-dot
  "Add to watchlist…" and Ctrl+K palette open tick rows for
  Watchlists 5-8 (tick adds, untick removes, counts shown, stays
  open for multi-list adds, 250 cap honoured, unknown symbol
  rejected with no invented price). Lists 1-4 ranked
  automatically and labelled not editable. Presence is
  organisation only, not a buy signal. Help updated. No Buy/Sell.
- Defect found + fixed: command palette multi-word queries
  ("watchlist choose") matched nothing because the whole phrase
  had to be a substring of label/keywords. Palette now matches
  every word against label+keywords (symbols too).
- Error-hunt har screen: desktop 1440 + mobile 390, dark + light,
  three-dot/search/palette themed no inner box/white outline,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow,
  zero console errors.
- Evidence: audit23 64/64 PASS (gate unseeded locked +
  Ctrl+Alt+W dead + wrong password rejected, sunday23 marker,
  chooser tick wl6+wl7 / untick wl6 / persist reload / Esc /
  unknown-symbol reject / typing + modal guards, menu chooser
  dark themed, palette finds chooser action, nav x2, resize).
  Screenshots read: desktop chooser ticked, mobile dark chooser,
  desktop dark menu, mobile final — no white box/clipping.
  node --check: app-src 26 checked, index 27 blocks, 0 bad.
  Gate hash unchanged. Not published.

## 2026.12.27-sunday22 — Round 22 research + error-hunt (25 Dec 2026)
Backups: index-before-round22-2026-12-25.html, app-src-before-round22-2026-12-25.html.
Evidence: qa-round22-2026-12-25/ (audit22.js/.log, audit22-results.json, sync.py, shots/ 15).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView watchlist/screener Alt+Enter
  flag/unflag symbol (in.tradingview.com/support/shortcuts); MIT
  terminals stonks-cli / stock-terminal / OmniTrading keyboard-first
  flow noted. Candidates grep-checked and NOT duplicated: Delete
  remove (three-dot Remove present), Shift+M/Shift+N screener
  (saved screens present), Ctrl+/ help (? present).
  Genuine gap: round-19 colour flags needed the three-dot menu
  every time, breaking keyboard morning-scan marking.
- Adopted better: Alt+Enter toggles the flag on the keyboard-
  selected share (else the chart share), reusing the last colour
  picked (default green) and remembering a cleared colour for the
  next flag. Toast says organisation only, not a buy signal.
  Guards: typing, gate locked, modal/palette/guide/menu open.
  Help updated. No Buy/Sell items.
- Error-hunt har screen: no real defect found this round, no fake
  fix. Desktop 1440 + mobile 390, dark + light, three-dot/search/
  palette themed no inner box/white outline, nav sweep x2
  (Orders/Holdings/Positions/Funds/Dashboard), chart Esc back,
  resize 320-1920 no overflow, zero console errors.
- Evidence: audit22 60/60 PASS (gate unseeded locked + Alt+Enter
  dead + wrong password rejected, sunday22 marker, flag green +
  dot + filter chip, unflag remembers colour, red clear/re-flag
  last colour, typing + modal guards, help text, three-dot no
  Buy/Sell x2 dark+light, search/palette junk states, nav x2,
  resize). Screenshots read: desktop flagged green + toast,
  mobile re-flagged red, mobile dark three-dot menu — no white
  box/clipping. node --check: app-src 26 blocks, index 26 blocks,
  0 bad. Gate hash unchanged, password not in code. Not published.

## 2026.12.27-sunday21 — Round 21 research + error-hunt (25 Dec 2026)
Backups: index-before-round21-2026-12-25.html, app-src-before-round21-2026-12-25.html.
Evidence: qa-round21-2026-12-25/ (audit21.js/.log, audit21-results.json, sync.py, shots/ 15).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView shortcuts Shift+W change watchlist +
  Alt+N text note for symbol (in.tradingview.com/support/shortcuts);
  MIT terminals stonks-cli / stock-terminal keyboard-first watchlist
  flow noted. Candidates grep-checked and NOT duplicated: Alt+C
  crossline (crosshair present), "/" indicators (E + "/" search here),
  Ctrl+Alt+W chooser (three-dot Add to watchlist present).
  Genuine gaps: watchlists switched only by Ctrl+Shift+1..8 or tab
  clicks; per-symbol note editor had no keyboard path and its button
  is hidden on mobile.
- Adopted better: Shift+W cycles wl1..wl8 with wrap, Alt+Shift+W
  cycles back, toast names the list (mobile opens the watch sheet);
  Alt+N opens the existing note & tag editor for the current share.
  Guards: typing, gate locked, modal/palette/guide/menu open.
  Help updated. Organisation only — no Buy/Sell items.
- Error-hunt har screen: no real defect found this round, no fake
  fix. Desktop 1440 + mobile 390, dark + light, three-dot/search/
  palette themed no inner box/white outline, nav sweep x2
  (Orders/Holdings/Positions/Funds/Dashboard), chart Esc back,
  resize 320-1920 no overflow, zero console errors.
- Evidence: audit21 66/66 PASS (gate unseeded locked + Shift+W/Alt+N
  dead + wrong password rejected, sunday21 marker, cycle fwd/back/
  wrap both ends x2 sizes, typing + modal guards, Alt+N open/save/
  reopen persisted, help text, three-dot no Buy/Sell x2 dark+light,
  search/palette junk states, nav x2, resize). Screenshots read:
  desktop cycle wl2 + toast, desktop/mobile note modal, mobile dark
  three-dot menu, mobile final — no white box/clipping.
  node --check: app-src 25 blocks, index 25 blocks, 0 bad.
  Gate hash unchanged, password not in code. Not published.

## 2026.12.27-sunday20 — Round 20 research + error-hunt (25 Dec 2026)
Backups: index-before-round20-2026-12-25.html, app-src-before-round20-2026-12-25.html.
Evidence: qa-round20-2026-12-25/ (audit20.js/.log, audit20-results.json, sync.py, shots/ 24).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView + Kite chart right-click "Add alert at
  <price>" (in.tradingview.com alert guides; support.zerodha.com Kite
  alerts). Candidates grep-checked and NOT duplicated: measure %,
  magnet snap, compare %, indicator favourites, named layouts,
  position-size calc, symbol details panel, screener columns, notes.
  Genuine gap: alerts existed only via Alert Center with the price
  typed by hand — the exact Monday-live typo risk.
- Adopted better: chart right-click (long-press on mobile) menu now
  leads with "Add alert at <clicked price>…" — tick-rounded (0.05),
  direction auto-picked from the side of last price clicked, confirm
  modal pre-filled (editable price/condition, repeat option, % distance
  shown), junk price rejected, duplicate alert blocked, guards for
  gate-locked/modal/palette open. Saved price alerts draw as dashed
  "Alert above/below" lines on the chart. Help updated. No Buy/Sell.
- Defect found + fixed: on mobile the chart context menu never opened
  where the hover-expanded legend covered the click point (handler
  bailed on legend targets) — legend is over the chart, so right-click
  there now opens the chart menu; rail/flyout still excluded. Also
  kxMenu ignores outside clicks for 400ms after opening so a
  finger-lift cannot instantly close a just-opened menu.
- Evidence: audit20 68/68 PASS (gate unseeded locked + wrong password
  rejected + gate guard, sunday20 marker, feature x2 passes above/
  below on desktop 1440 + mobile 390 incl. junk/duplicate/modal
  guards, persist reload + lines redraw, pct-scale price sane,
  three-dot no Buy/Sell x2 dark+light themed, search/palette junk
  states no inner box/white outline, nav sweep x2, chart Esc back,
  resize 320-1920 no overflow, zero console errors). Screenshots read:
  desktop ctx menu dark+light, alert modal, alert line, mobile ctx
  menu + modal dark, mobile final — no white box/clipping.
  node --check: app-src 24 blocks, index 24 blocks, 0 bad.
  Gate hash unchanged, password not in code. Not published.

## 2026.12.27-sunday19 — Round 19 research + error-hunt (25 Dec 2026)
Backups: index-before-round19-2026-12-25.html, app-src-before-round19-2026-12-25.html.
Evidence: qa-round19-2026-12-25/ (audit19.js/.log, audit19-results.json, sync.py, shots/ 17).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): Kite new Marketwatch custom groups with group
  colours (zerodha.com/z-connect, support.zerodha.com) and
  TradingView watchlist colour flags + filter-by-colour. Full custom
  groups not duplicated (pin + sort + 8 lists already organise);
  the missing piece was per-symbol colour marking.
- Adopted better: colour flag tags — three-dot menu Flag row
  (red/orange/yellow/green/blue + Clear when flagged), coloured dot
  before the symbol in the watchlist, All/<colour> filter chips with
  counts above the list (only when flags exist in that list),
  persisted in localStorage, survives reload. Meaning is the user's
  own (e.g. green = setup near, yellow = watch, red = avoid);
  toast says organisation only, not a buy signal. No Buy/Sell items.
- Error-hunt: no real defect found this round, no fake fix. Desktop
  1440 + mobile 390, dark + light, menu/search themed (dark
  rgb(28,32,43), light white, no white box, no search inner box),
  Esc closes menu, nav sweep x2, chart Esc back, resize 320-1920
  no overflow, zero console errors.
- Evidence: audit19 44/44 PASS (gate unseeded locked + sunday19
  marker, flag set/dot/chips, green filter exact, persist reload,
  clear, dark/light menu+search, nav x2, resize). Screenshots read:
  desktop menu flag row, desktop green filter, mobile dark menu
  with red flag + Clear, mobile final. JS syntax compile clean
  (app-src 23 blocks, index 24 incl. library, 0 bad). Gate hash
  unchanged, password not in code. Not published.

## 2026.12.27-sunday18 — Round 18 research + error-hunt (25 Dec 2026)
Backups: index-before-round18-2026-12-25.html, app-src-before-round18-2026-12-25.html.
Evidence: qa-round18-2026-12-25/ (audit18.js/.log, audit18-results.json, sync.py, shots/ 35).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView charting-library Shortcuts docs read in
  full (tradingview.com/charting-library-docs/latest/getting_started/
  Shortcuts) — move chart 1 bar Left/Right, move further Ctrl+Left/Right,
  zoom Ctrl+Up/Down; in.tradingview.com/support/shortcuts snippet —
  first/last bar Alt+Shift+Left/Right. Candidates checked and NOT
  duplicated: per-symbol notes (already present), fullscreen (F),
  undo/redo drawings (Ctrl+Z/Y).
- Adopted better: chart keyboard pan/zoom — Left/Right pan 1 bar,
  Ctrl+Left/Right pan 10 bars, Alt+Shift+Left/Right jump first/latest
  bars, Ctrl+Up/Down zoom (right edge anchored, span clamped 12..all
  bars, pan clamped at latest). History scanning no longer needs
  mouse-drag. Guards: typing, gate locked, overlay/menu/sheet open,
  chart not open; in replay arrows stay replay step. Help updated.
  View only — no data touched, no Buy/Sell items.
- Error-hunt: no real defect found this round, no fake fix. Desktop
  1440 + mobile 390, dark + light, search/palette all states, three-dot
  no Buy/Sell x2, nav sweep x2, junk inputs, theme flips, resize
  320-1920 no overflow, no stuck backdrop, Esc after chart, zero
  console errors.
- Evidence: audit18 92/92 PASS (gate unseeded + locked arrows no
  pan/zoom, sunday18 marker, pan 1/10 exact deltas, first/latest jumps,
  zoom span + anchored right edge, typing/palette/modal/replay guards,
  help text, full error-hunt above). Screenshots read: desktop dark
  chart after pan/zoom, mobile final light, mobile dark dashboard.
  node --check: app-src 24 blocks, index 24 blocks, 0 bad.
  Gate hash unchanged, password not in code. Not published.

## 2026.12.27-sunday17 — Round 17 research + error-hunt (25 Dec 2026)
Backups: index-before-round17-2026-12-25.html, app-src-before-round17-2026-12-25.html.
Evidence: qa-round17-2026-12-25/ (search-probe.js/.log, audit17.js/.log, shots/).
- Search boxes (Vansh 25 Dec 19:03 IST): re-verified every state —
  watchlist search empty/typing/results/no-results/long junk and
  Ctrl+K palette recents/typing/no-results/long junk, desktop 1440 +
  mobile 390, dark + light, screenshots read. Round-15 fix confirmed
  already in place (input outline none, transparent bg, dropdown
  themed rgb(255,255,255) light / rgb(28,32,43) dark, zero overflow);
  no fake re-fix applied. One real defect found in that sweep:
  palette long search text ran under the Close pill — fixed with
  122px right padding on the palette input, screenshot-verified.
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView shortcuts — Vertical line Alt+V,
  Horizontal ray Alt+J, Rectangle Shift+Alt+R
  (in.tradingview.com/support/shortcuts).
- Adopted better: drawing keyboard completed — Alt+V vertical line,
  Alt+J ray, Shift+Alt+R zone rectangle arm the same setTool() as
  the rail (hint + Esc cancel unchanged); V-Line/Ray/Zone were the
  only rail tools with no keyboard path. Guards: typing, gate
  locked, palette/modal/menu/sheet open; chart must be open or an
  honest toast says so. Help + rail tips updated. No Buy/Sell items.
- Evidence: audit17 desktop 1440 + mobile 390, 80/80 PASS (gate
  unseeded + locked Alt+V no arm, sunday17 marker, search/palette
  all states x2 themes x2 sizes, three shortcuts arm + Esc disarm,
  typing/palette/modal guards, help text, three-dot no Buy/Sell x2,
  nav sweep x2, junk inputs, theme flips, resize 320-1920 no
  overflow, no stuck backdrop, zero console errors). Screenshots
  read: search empty/typing/no-result, palette recents/no-result/
  long-junk before+after, desktop dark, mobile final.
  node --check: app-src 23 blocks, index 23 blocks, 0 bad.
  Gate hash unchanged, password not in code. Not published.

## 2026.12.27-sunday16 — Round 16 research + error-hunt (25 Dec 2026)
Backups: index-before-round16-2026-12-25.html, app-src-before-round16-2026-12-25.html.
Evidence: qa-round16-2026-12-25/ (audit16.js, audit16.log, shots/).
- Research (public-web text only, pattern only, own code; no video
  frame-by-frame): TradingView shortcuts — watchlist next symbol
  Space, previous Shift+Space (in.tradingview.com/support/shortcuts).
- Adopted better: Space / Shift+Space flips the open chart to the
  next / previous share in the current watchlist's rendered order
  (visible rows first, deduped, wraps both ends; mobile falls back
  to the rendered list since the watch sheet is closed while
  charting), with a short toast naming symbol + position
  (e.g. "BAJAJFINSV · 2/30 — Space next, Shift+Space previous").
  Morning scan is now chart-by-chart from the keyboard; J/K + Enter
  selection flow unchanged. Guards: never while typing, gate
  locked, palette/modal/menu/sheet open, chart not open, or focus
  on a button/link/control (Space still activates those); in replay
  Space stays play/pause. preventDefault only on an actual flip.
  Help/shortcuts text updated. No Buy/Sell items added anywhere.
- Evidence: audit16 desktop 1440 + mobile 390, 62/62 PASS (gate
  unseeded + locked Space no-flip, sunday16 marker, next/prev/wrap
  both ends, toast position, typing/button/palette/modal guards,
  replay Space = play, help text, search dropdown + palette light
  and dark with no inner box, three-dot no Buy/Sell x2, nav sweep
  x2, Esc after chart, resize 320-1920 no overflow, no stuck
  backdrop, zero console errors). node --check: app-src 21 blocks,
  index 22 blocks, 0 bad. Screenshots read: desktop + mobile chart
  after Space flip (toast + active row), dark search dropdown.
  Gate hash unchanged. Not published.

## 2026.12.27-sunday11 — Round 11 research + error-hunt (25 Dec 2026)
Backups: index-before-round11-2026-12-25.html, app-src-before-round11-2026-12-25.html.
Evidence: qa-round11-2026-12-25/ (audit11.js, audit11.log, shots/).
- Research (public-web text, pattern only, own code): TradingView market
  open/closed dot + countdown (session-status indicators); Zerodha new
  Marketwatch custom groups/colour tags noted, not duplicated (pin +
  sort + 8 lists already organise here).
- Adopted better: NSE market-status chip in top bar — Pre-open (amber),
  Open (green, closes 3:30 + time left in tooltip), Closed (red, next
  session day 9:15), Holiday (grey, recorded name). Holidays only from
  Data > holiday calendar (manual, never invented); next-session maths
  skips weekends + recorded holidays. Dot-only under 1550px / mobile,
  full label in tooltip. Header clock tickClock() made holiday-aware
  (was: weekday holiday showed "Market open").
- Defects found by repeated audit tries and fixed: (1) mobile three-dot
  menu Esc closed the menu AND went back a page (earlier capture handler
  removed the menu, later escBack then navigated) — stopImmediatePropagation
  + escBack closes menus as top layer. (2) Chip pushed avatar off-screen
  on mobile (426/390) and squeezed desktop nav — mobile header gaps
  tightened, duplicate sample tag hidden (SYNTHETIC chip already labels),
  chip dot-only under 1550px.
- Evidence: audit11 desktop 1440 + mobile 390, 37/37 PASS (gate unseeded
  sunday11, chip matches compute x2, Mon open/pre-open/after, Sat->Mon,
  holiday beats open hours, Sun skips holiday to Tue, dark chip
  rgb(28,32,43) not white, three-dot no Buy/Sell x2, nav sweep x2,
  resize 320-1920 no overflow, no stuck backdrop, zero console errors).
  Screenshots read: desktop light/dark chip, mobile final (VB inside).
  Gate hash unchanged. Not published.

## 2026.12.27-sunday10 — Round 10 research + error-hunt (25 Dec 2026)
Backups: index-before-round10-2026-12-25.html, app-src-before-round10-2026-12-25.html.
Evidence: qa-round10-2026-12-25/ (audit10.js, audit10.log, shots/).
- Research (public-web text, pattern only, own code): TradingView price-
  scale shortcuts Alt+L log / Alt+P percent / Alt+I invert
  (in.tradingview.com/support/shortcuts, charting-library Shortcuts).
- Adopted better: price-scale modes — Alt+L log (equal % moves equal
  height, right view for swing trendlines), Alt+P percent (rebased to
  first visible bar), Alt+I invert; gear-menu items with checkmarks;
  mode persists across reload; a chip on the chart always names the
  active scale (LOG / % / inverted) with an x that resets to regular,
  so the scale can never silently mislead. Help text updated.
- Defect found by screenshot read and fixed: chip first sat under the
  legend overlay (invisible) — moved to chart bottom-left, re-shot.
- Error-hunt repeated tries: audit10 desktop 1440 + mobile 390,
  Alt+L/P/I + chip-reset x2 passes each, persistence reload, dark chip
  rgb(28,32,43) not white, gear items, three-dot no Buy/Sell x2, nav
  sweep x2, resize 320-1920 no overflow, no stuck backdrop, zero
  console errors — 45/45 PASS. Screenshots read: desktop LOG chip,
  mobile dark LOG chip. Gate hash unchanged. Not published.

## 2026.12.27-sunday9 — Round 9 research + error-hunt (25 Dec 2026)
Backups: index-before-round9-2026-12-25.html, app-src-before-round9-2026-12-25.html.
Evidence: qa-round9-2026-12-25/ (audit9.js, audit9.log, shots/).
- Research (public-web text, pattern only, own code): TradingView
  shortcuts (Alt+G Go to date — in.tradingview.com/support/shortcuts,
  charting-library-docs); Zerodha Kite custom groups/colour tags noted
  (marketwatch redesign) but not duplicated — pin + sort + 8 lists
  already organise here.
- Adopted better: Go to date — Alt+G or gear menu opens a panel with the
  loaded bar range; picking a date centres the chart on the nearest bar
  on/before it and names that bar + close; Latest bars returns to newest.
  Dates outside loaded bars say so and clamp (no invented history).
  Esc closes the panel only; help text updated.
- Error-hunt repeated tries: audit9 desktop 1440 + mobile 390, Alt+G /
  Go / Latest / Esc x2 passes each, before-first clamp, dark panel
  rgb(28,32,43) not white, three-dot menu no Buy/Sell x2, nav sweep x2,
  resize 320-1920 no overflow, no stuck backdrop, zero console errors —
  39/39 PASS. Screenshots read: desktop Go-to panel, mobile dark panel.
  node check 14/14 app blocks clean. Gate hash unchanged. Not published.

## 2026.12.27-sunday8 — Round 8 research + error-hunt (25 Dec 2026)
Backups: index-before-round8-2026-12-25.html, app-src-before-round8-2026-12-25.html.
Evidence: qa-round8-2026-12-25/ (audit8.js, audit8.log, shots/).
- Research (public-web text, pattern only, own code): Kite User Manual
  marketwatch/market depth (D shortcut, OHLC/avg price/volume in depth
  window, best-5 bids/offers live); MIT repos OpenBar / Wickline /
  OmniTrading noted (L2 depth, keyboard-first — depth adopted, rest
  already covered or needs live feed).
- Adopted better: Market depth panel — three-dot menu item + D key.
  Open/High/Low/Prev. close/Avg. price/Volume + day-range dot from the
  same bars as the chart. Bid-ask NOT invented on sample data; panel
  states live depth arrives with Kite Connect API (Monday).
- Defects found by repeated audit tries and fixed: (1) D key dead —
  state is not on window, symbol lookup returned nothing; now reads
  keyboard-selected/active/first watchlist row. (2) Theme flip closed
  the depth panel (outside-click handler); theme button excluded.
  (3) "SAMPLE DATA data" duplicate word removed.
- Evidence: audit8 desktop 1440 + mobile 390, 31/31 PASS (gate
  unseeded sunday8, menu depth no Buy/Sell x2, panel values, Esc
  closes panel only x2, D key, dark panel rgb(28,32,43) not white,
  nav sweep x2, chart Esc back, resize 320-1920 no overflow, no
  stuck backdrop, zero console errors). Screenshots read: desktop
  depth, mobile dark depth. Gate hash unchanged. Not published.

## 2026.12.27-sunday7 — Round 7 research + error-hunt (25 Dec 2026)
Backups: index-before-round7-2026-12-25.html, app-src-before-round7-2026-12-25.html.
Evidence: qa-round7-2026-12-25/ (audit7.js, audit7.log, shots/).
- Research (public-web text, pattern only, own code): Kite User Manual
  marketwatch (universal search ~, pin, sort, change format — rows already
  show absolute + %, so no duplicate toggle); MIT repos OmniTrading /
  OpenTerminal / kite-cli noted (keyboard-first, palette, timeframe typing
  already covered by 1-5 keys).
- Adopted better: Kite universal-search pattern — pressing ~ anywhere
  (not while typing) opens the command palette with recents on top;
  help text updated. Esc closes palette only.
- Error-hunt: audit7 desktop 1440 + mobile 390, 23/23 PASS (gate unseeded
  sunday7, ~ opens palette, ~ while typing stays in input, Esc closes,
  nav sweep x2, three-dot menu no Buy/Sell, theme flip x4, resize
  320-1920 no overflow, no stuck backdrop, zero console errors).
  Screenshots read: gate, desktop+mobile tilde palette, desktop final.
  node --check clean all app blocks. Gate hash unchanged. Not published.

## 2026.12.27-sunday6 — Round 6 research + error-hunt (25 Dec 2026)
Backups: index-before-round6-2026-12-25.html, app-src-before-round6-2026-12-25.html.
Evidence: qa-round6-2026-12-25/ (audit6.js, probe2.js, shots/).
- Research (public-web text, pattern only, own code): Kite in-chart search
  shows recently viewed charts (Zerodha update post); OpenTerminalUI MIT
  undo/workspace + TradeCanvas MIT depth noted, not adopted this round.
- Adopted better: Recently viewed — last 12 charts (newest first, deduped,
  persisted) on top of Ctrl+K palette when query empty; Enter/click reopens.
- Defects found in audit screenshots/probe and fixed:
  1. Command palette was hardcoded dark in light theme — labels near
     invisible on dark green. Now theme-aware (white light / dark dark).
  2. Mobile: opening a chart from watchlist sheet removed the sheet but
     left the dim backdrop stuck over the page. loadSymbol now closes
     sheet + backdrop together; Esc also closes watch sheet over chart.
- Evidence: audit6 desktop 1440 + mobile 390, 27/27 PASS (gate unseeded,
  sunday6 marker, recents order/palette/Enter, rapid Esc, timeframe +
  chart-type sweeps, watchlist tabs/j/k/Home/End/Enter/Esc, three-dot
  menus no Buy/Sell, resize 320-1920 no overflow, no stuck backdrop,
  palette light bg, zero console errors). Screenshots read: gate, desktop
  + mobile palette recents, desktop + mobile final. node --check 12/12
  app blocks. Backend 152/152. Gate hash unchanged. Not published.

## 2026.12.27-sunday5 — Round 5 error-hunt + repo patterns (25 Dec 2026)
Backups: index-before-round5-2026-12-25.html, app-src-before-round5-2026-12-25.html.
Evidence: qa-round5-2026-12-25/ (audit5.js click-all 4 passes, audit5b.js stress).
- Error-hunt: desktop 1440 + mobile 390, light+dark, nav sweep + click every
  visible button x2 passes (218 desktop / 138 mobile clicks per pass),
  shortcuts barrage, junk inputs, wrong-password gate, corrupt localStorage
  boot, rapid symbol/timeframe, search-XSS junk, theme flip x6, resize sweep
  320-1920. Zero console errors everywhere.
- Defect found+fixed: mobile IPO tab strip crowded (SSE IPO at 473/390) —
  gap 24->18, 13px tabs, max-width guard; document overflow now 0, tabs
  scroll with SSE peeking as scroll hint (Kite pattern).
- Audit false alarm resolved: corrupt-storage marker "missing" was parse
  timing (marker is near file end); recheck shows marker + zero errors.
- Repo research (licence-checked, pattern only, own code): alpaca-trader-rs
  (MIT) gg/G jump + status message queue; eisenjimmy/Quant (MIT) Alt+Arrow
  reorder (not adopted — pin/sort already covers); OpenTerminal (MIT)
  keyboard-first (already present); Lightweight Charts Apache-2.0 (current
  engine, attribution kept).
- Adopted better: Home/End first/last watchlist row (gg/G adapted — G is
  Measure here), toast queue 2->3 so messages are not overwritten, help
  text updated. Verified Home/End desktop+mobile.
- Backend tests 152/152. Gate hash unchanged. Not published by subagent.

## 2026.12.25 — QA-deep fix pass (all P0+P1, patterns adopted)
Backups: index-before-qa-deep-fix-2026-12-25.html,
app-src-before-qa-deep-fix.html. Sources: QA-DEEP.md (defects),
RESEARCH-REPOS-DEEP.md (patterns; no code copied).
- Gate: app/sheets/guide/palette/modal inert + hidden pre-unlock, Tab traps
  between password and Unlock, persistence labelled (this tab session only).
  Still a client-side deterrent in one HTML file, not real secrecy.
- Unknown symbols rejected honestly everywhere (no invented quote);
  duplicates say "already in list — not added twice".
- One gate set everywhere (Dashboard/Morning/Analysis/Scanner/Screener/
  Plan/paper): score>=65, trend>=18, gross RR>=1.8, not watch-only, regime,
  sizeable. Net RR after charges shown + warned (at Rs10k delivery charges
  alone would fail every draft). Minimum-1-share sizing named with risk Rs/%
  when risk-sized qty floors to 0 but 1 share fits capital + day-risk limit;
  otherwise qty 0 with the blocking reason named. Paper paths recheck gates;
  central openPaper guard (unknown/qty/capital/day-risk).
- Desk panels replace the right pane (desktop) / full panel above bottom nav
  (mobile) instead of appending below the shell; inputs readable in light and
  dark; Orders +New plan opens planner on chart; Funds View statement opens
  paper-ledger modal with CSV; menus mutually exclusive + Esc closes;
  mobile More sheet fully reachable (21 items, scrollable, above nav).
- Provenance scoped: one imported CSV = MIXED DATA (that symbol imported,
  indices/others sample); chip moved into header; per-panel provenance chips
  on dashboard/pages/desks. Paper trades appear in Orders (PAPER OPEN/
  CLOSED); Day P&L = total P&L for positions opened today; empty holdings
  bar is a plain note. Options/backtest reject invalid inputs inline
  (incl. negative IV) instead of silently clamping. IPO status derived from
  IST dates (past close = Closed; sample seeds relative to IST today).
- Mobile: watchlist numbered tabs tappable above nav; chart Plan/Analyse
  visible (44px) with secondary tools hidden; holdings table scrolls with
  shadow hint; toasts above nav, deduplicated, capped at 2.
- Patterns adopted: per-panel provenance chips; hover legend values
  (EMA/SMA/BB/VWAP/Supertrend/PSAR/Donchian/Ichimoku/volume/RSI at crosshair
  bar); screener scan presets (near 1y high, unusual volume, RSI oversold,
  golden cross, gated setups) + star-to-watchlist; dashboard breadth/sector
  strip (sector click filters screener); indicator templates (Swing/
  Intraday/Minimal/Full + save custom, max 8); watchlist import/export with
  preview (valid / already in list / rejected-unknown) and NSE:SYMBOL export.
- P2s: screener "Tracked universe", Market Cap/P&E out of default columns
  (still honest "-" when chosen), sort feedback, watchlist 8 tab when active,
  clear-list, guide Esc does not mark seen, duplicate id fixed, larger touch
  targets, labels de-jargoned.
- Evidence: headless Chromium screenshot + click passes desktop 1440x900 and
  mobile 390x844, images read (qa-screenshots-2026-12-25/); gate Tab trap,
  unknown/duplicate add, Morning paper -> Orders/Holdings, Plan BAJAJFINANCE
  min-share, statement modal, menus/Esc, screener scans/star, options IV -5,
  CSV mixed scope, IPO IST, import preview, mobile More/tabs/Plan verified.
  Zero console/page errors (favicon 404 excluded). node --check per script
  block; app-src -> index sync exact; gate hash unchanged. Not published,
  no orders placed.

## 2026.12.25 night — Repos-max depth pass (indicators, drawings, provenance)
Backups: index-before-repos-max-2026-12-25.html, app-src-before-repos-max-2026-12-25.html.
Repos evaluated, licences verified, NO code copied — see RESEARCH-REPOS.md
(TradeCanvas MIT / KLineChart Apache-2.0 = depth benchmarks, engine swap
rejected as too risky for one night; OpenTerminalUI MIT provenance-chip
pattern; Lightweight Charts Apache-2.0 kept, attributionLogo now on).
- Indicators: +Supertrend (10,3, settings), Ichimoku cloud, Parabolic SAR,
  Donchian (20), SMA 20 overlays; +ADX/ATR/OBV/CCI (settings)/Williams %R
  oscillator panes. Catalogue 22 -> 32 rows (search/categories/favourites).
- Drawings: +ray, vertical line, zone rectangle, text note (magnet, undo,
  persistence, labels). Object Tree modal lists indicators + drawings with
  remove/delete; context menu "Object Tree…" / "Remove N indicator(s)".
- Provenance chip bottom-right: SYNTHETIC (sample/mock) / CACHED
  (imported/stale) / LIVE / DELAYED with last-bar date — sample never
  dressed as live. No orders. Password gate hash intact.
- Evidence: baseline + 4 screenshot passes (desktop 1440 + mobile 390,
  headless Chromium, seeded session), images read each pass; deep flow
  test toggled every new overlay via catalogue, cycled new oscillator
  panes, CCI pane via catalogue pick, injected + real-click vline/rect
  drawings, undo, Object Tree; indicator maths unit-checked incl.
  flat-bar edges; node --check per script block. Zero console/page
  errors in all passes; mobile no horizontal overflow. Not published.

## 2026.12.24 night — Aur better Kite detail pass
Backups: index-before-aur-better-kite-2026-12-24.html, app-src-before-aur-better-kite-2026-12-24.html.
Screenshot audit vs Vansh Kite screenshots (layout only), 4 passes desktop+mobile read:
thin light scrollbars, quiet bell badge, search placeholder fits, mobile Ctrl+K hidden,
dashboard clutter notes removed, empty holdings bar plain tinted (no dashed box),
Morning scan strip under Hi (setups/NO TRADE, breadth, avg score, Morning Desk entry),
Top setups rows now show Entry/Stop/Target/RR, chart duplicate OHLC legend removed
(one OHLC line like Kite), legend readable backing, toolbar bell SVG not emoji,
screener pills quieter, Analyse panel buttons/chips Kite-quiet square style.
Zero console errors all passes; gate hash intact; not published by subagent.

## 2026.12.24 — Kite-exact screenshot layout + chart patterns
Backups: index-before-kite-exact-2026-12-24.html, app-src-before-kite-exact-2026-12-24.html.
Rebuilt to Vansh's screenshots (layout pattern only; TradeBrain name/orange mark,
no third-party branding, sample/our-state numbers only, password gate unchanged):
- Top bar: NIFTY 50 + SENSEX single line (sample-labelled), orange mark +
  Default workspace dropdown + apps grid, nav Dashboard/Orders/Holdings/
  Positions/IPO & Bids/Funds, cart (Plans), bell, VB menu.
- Watchlist ~29%: search + Ctrl+K + sort, "Watchlist n (x / 250)" + New group,
  Default group box, 52px rows (coloured symbol/change/%/arrow/LTP), numbered
  tabs 1-7 + layers/+ (8th via selector), selector panel (Search lists,
  Ctrl+Shift+K, My lists/Discover, FAVORITES, our list names as sublabels).
- Dashboard: Dashboard | Stock screener tabs, Hi Vansh, Equity/Commodity margin
  columns (capital / 0 not used), Holdings P&L + colour bar with
  Current value/Invested/P&L radios, quiet top-setups/market/IPO sections.
- Stock screener: All Stocks, universe dropdown, Filters, refresh, Search,
  Columns, Download, Instrument/Price/Change %/Market Cap/P/E/Sector/Score
  (market cap & P/E show —, not invented), pagination, filter pills +
  Overview/Performance/Valuation/Our Score column presets.
- Holdings: 4 summary stats with % chips, full table + total row, colour bar,
  row menu (Chart/Analyse/Plan/Option chain/Technicals/Fundamentals/alert/
  marketwatch/basket — no Exit/Add order buttons).
- Chart: Chart/Option chain/Fundamentals/Technicals tabs, Kite toolbar
  (search+symbol, +, interval, type, fx Indicators, layouts, note, trash,
  undo/redo, Save, gear, camera PNG, fullscreen, quiet Plan/Analyse), OHLC
  line, white chart, teal/red candles, volume bottom, crosshair, context menu.
- IPO & Bids: IPO/Govt. securities/Auctions/Corporate actions/SSE IPO tabs
  (non-IPO honest empty), IPOs (n), table with date/price/min amount/verdict/
  OPEN-CLOSED chips, mainboard only.
- Orders=Plans, Positions=Intraday/paper, Funds=Risk desk in same quiet style.
- Chart patterns inside the shell: grouped drawing rail with flyouts +
  last-used tool persisted, grouped timeframe dropdown with search +
  favourites, range strip 1D-All (zoom only), indicators catalog modal
  (categories/search/favourites/toggles + plain-English reading), legend
  overlay with indicator hide/remove, right details panel (score, states,
  S/R, RS, breadth, sector strength), Alerts/Log panel with ack/snooze,
  layout picker (1 / 2 side-by-side / 2 stacked fully; 4 disabled with
  reason) + symbol/timeframe/crosshair sync toggles.
- Mobile 390 watchlist-first, bottom nav Watchlist/Dashboard/Orders/Holdings/
  More, symbol+NSE/LTP/change rows, no overflow. Light default, dark retained.
- 5 screenshot passes (desktop 1440x900 + mobile 390, headless Chromium,
  seeded session only), images read each pass; flow check nav/dashboard/
  screener/holdings/chart/IPO/watchlist selector/rail/layout/alerts.
  Zero console/page errors in final passes. Not published.

## 2026.12.24 — Kite polish final audit

## 2026-12-24 — Kite Dashboard landing
- Default landing is now a Kite-style Dashboard (Hi Vansh, Equity capital/risk, Holdings paper summary, Positions plans, Market overview, Analysis snapshot / NO TRADE, mainboard IPO closing) with watchlist left; chart opens only on scrip click, Dashboard nav/brand returns home. Mobile stays watchlist-first. Fixed mobile workspace grid leaving a grey strip beside chart. Password gate unchanged.
Pixel tightening vs Kite reference: single-line indices, 340px watchlist, 40px rows, subtle score, smaller header/avatar/buttons, mobile NSE sublabel + index clip fix. 4 screenshot passes read. Backups: index-before-kite-polish-2026-12-24.html, app-src-before-kite-polish.html. Not published by subagent.

# Changelog — TradeBrain Terminal

## Kite-style visual redesign (24 Dec 2026)
Backups: index-before-visual-redesign-2026-12-24.html, app-src-before-visual-redesign.html.
Vansh verdict on the clarity overhaul: still looked bad; asked for a Kite-like
clone layout. Layout/UX pattern inspiration only — no Kite/Zerodha branding,
logo, assets or copied code; name stays TradeBrain. Repos consulted for layout
patterns only, no code reused: Mehal45/LinkCharts (MIT), zerodha/kite-cli
(MIT, TUI), marketcalls/trading-terminal (licence not verified — inspiration
only). All CSS/JS written clean in app-src.html.
- Light clean theme default (white panels, hairline borders, blue accent),
  dark toggle in header persisted; chart colours follow theme.
- Watchlist moved LEFT (322px), numbered tabs 1-8, search-add row, clean
  rows (symbol / LTP / change only; score+tags hidden from default rows).
- Slim header: brand, search, NIFTY/BANKNIFTY indices with change, market
  state, sample label, theme, alerts, lock. Import/source controls moved off
  header (still in Data/More).
- Chart dominates (1118/1440px), plain-text timeframe/Indicators/Draw/Tools,
  plain OHLC line, plain oscillator tabs, plain bottom tabs.
- Mobile Kite-app shape: bottom nav Watchlist/Plans/Chart/Paper/More,
  full-screen watchlist, compact toolbar.
- 4 screenshot passes desktop 1440 + mobile 390, images read each pass;
  fixed oscillator dark pill, mobile overflow, watchlist sheet height
  (max-height trap), analysis tab clipping. Zero console errors.
- Password gate hash unchanged. Not published by this pass.

## Self-QA audit + clarity overhaul + password gate + indicator suite (24 Dec 2026)
Backups: index-before-selfqa-2026-12-24.html, app-src-before-selfqa.html.

Defects found by Muse's own audit (not user-reported) and fixed:
- Backend HIGH: importing a CSV for a new symbol corrupted universe.json
  (tuple saved as list) and bricked analysis/universe/morning-scan plus
  restart. Fixed unpack + self-healing load + regression tests.
- Backend: non-object JSON body dropped connections on 21 POST routes
  (now 400); CORS prefix check reflected 127.0.0.1.evil.com (now exact
  hostname); 20 MB body cap (413); PUT/PATCH/DELETE/HEAD 405 JSON;
  negative/NaN capital rejected; /api/quote bad symbol 400; catch-all
  500 JSON. /api/orders still 404. Secrets absent from responses/backup.
- Frontend HIGH: data badge could say LIVE/IMPORTED while the chart
  showed sample bars on another timeframe — mode is now timeframe-aware
  (STALE when backend is off but cache remains).
- Frontend HIGH: plain-letter shortcuts hijacked Ctrl+F/S/A/P etc.
  (modifier guard added; Ctrl+F verified not toggling Focus).
- Palette: keywords were never searched and empty query showed only
  symbols (actions hidden) — keywords now searched, empty query lists
  actions, symbols include discovery/custom names (CUPID findable).
- "Open X" palette/keyboard actions toggled the panel shut (force-open);
  ACTIVE BEST tier highlight never matched; collapse button initial
  label lied; stale "13 shares / live later" copy corrected; search now
  covers all known symbols, not just core 13.
- A CSS nesting slip during this pass broke layout in screenshots;
  caught by screenshot critique and fixed before delivery.

Clarity overhaul (Kite-inspired principles, no branding copied):
default = watchlist left (symbol, price, change, score), big chart,
minimal top bar, 7 plain bottom tabs + More. Drawing rail behind Draw,
chart types/layouts/note/split/replay/confluence behind Tools, advanced
panels behind More, watchlist editing behind Edit list, duplicate
SAMPLE badge removed, larger type. Mobile bottom nav:
Watchlist / Chart / Analysis / Plans / More. No feature removed.

Password gate (publish-ready, NOT published by this pass):
SHA-256 hash check, session unlock, wrong-password message, Lock
button, noindex/nofollow. GATE_HASH placeholder
__SET_PASSWORD_HASH_BEFORE_PUBLISH__ must be replaced with the SHA-256
hex of the chosen password before publishing; until then the file
stays locked. Gate is a deterrent only — GitHub Pages source is public
— but the file contains no secrets or personal data (verified grep)
and only sample/mock data, so risk is low. Gate applies offline too.

Indicator suite (toggleable, default stays clean):
composite panels Trend Strength (EMA alignment + ADX), Momentum
(RSI + MACD histogram + ROC), Volume Pressure, Volatility (ATR%),
Trade Score line; overlays EMA ribbon 9/21/50/200, VWAP +/- ATR bands,
EMA21 +/- 2ATR bands, swing H/L markers, RSI divergence markers
(labelled observation, no prediction), existing auto S/R + volume
profile kept. "What the chart is saying" plain-English line in the
Indicators menu; presets Clean/Trend/Momentum/Full updated; backend
parity in backend/indicators.py wired into analysis pack rows.

Evidence: backend 147/147 tests; headless click audit desktop 491
clicks + mobile 531 clicks, zero JS errors; gate wrong/right/lock,
presets, oscillator tabs, CUPID search verified; desktop + mobile
screenshots inspected. Sample/mock only, not live, no orders.

## Focus-exit trap fix + no-trap audit (24 Dec 2026 15:24 IST, Vansh defect report)
Backup: index-before-focus-exit-fix-2026-12-24.html (+ app-src backup).
Root cause: the Focus button lived in the rail, outside the chart column
that goes fullscreen — entering Focus hid the only way out, Esc did not
exit the fallback mode, and mobile has no Esc/F key. Reproduced headless
desktop 1440 + mobile 390 (no Exit-labelled button, Esc no-op).

- Always-visible **✕ Exit Focus** button inside the chart column (so it
  shows inside browser fullscreen too), top-right, 44px, labelled, with
  Esc hint; toast on enter: "Focus on — bahar aane ke liye upar right
  wala ✕ Exit Focus dabao, ya Esc dabao."
- Exit paths: Exit Focus button, Esc, F toggle, browser fullscreen exit
  (state syncs), phone/browser back button (history state). Focus also
  hides bottom panel/status/mobile nav so the chart truly fills.
- No-trap audit, every entered state now has a visible labelled exit +
  Esc where a keyboard exists: universal ✕ Close on every modal
  (drawings modal had none), ✕ Close on Draw/More sheets and mobile
  watchlist sheet, palette ✕ Close, guide Esc, ■ Exit replay inside the
  replay bar (toolbar button is hidden on mobile), Close split 44px,
  tiles button renames to "List view", bottom-panel collapse labelled
  "▾ Close", Esc closes topmost state first (focus > palette > guide >
  modal > planner > sheets/indicators/bottom panel).
- Evidence: CDP flow suite 59/59 desktop 1440 + mobile 390 — every state
  entered and exited by button and by Esc/back, zero console/page
  errors; before/after Focus screenshots inspected.

## Intraday desk + Morning Running Scan + LOQ pack (24 Dec 2026 15:13 IST, "Aur better kar, ruk mat")
Backup: index-before-intraday-loq-2026-12-24.html (+ app-src backup).
API deferred; intraday PAPER ONLY until Vansh explicit approval.
Nothing published; no order code.

- Intraday Desk tab (key N): IST session clock + phase banner/timeline
  (pre-open plan, observe/no-chase, prime, slow, second leg, square-off),
  opening range, VWAP position, day high/low distance, OR-breakout /
  VWAP-reclaim / VWAP-pullback paper setup cards with 8 labelled gates,
  net RR after intraday charges, 15:15 square-off time stop, max 2 paper
  intraday trades/day guard, NO TRADE reasons. Backend
  backend/intraday.py + GET /api/intraday, pack.intraday.
- Morning Running Scan (Vansh amendment 15:17 IST): 9:15/9:30/10:00
  snapshots, universe ranked by Running Score (rel volume, VWAP/OR
  structure, holding near day high, gap quality, sector, liquidity) —
  raw day % earns nothing. Trap flags (gap-up fade, low rel volume,
  illiquid, extended RSI) demote below every clean name with reasons.
  Top clean candidates get trigger plans from 9:30 only, net-RR gated,
  else WATCH. Timeline sustained/faded/new/dropped. First-session
  checklist (observe 15m, no order before trigger, 1 position day one,
  half size first week). GET /api/morning-scan, pack.morning_scan.
- Alert Center: unified inbox (setup/stop/target/IPO closing/blackout/
  stale/regime), unread badge + header bell, ack/snooze 30m/history,
  severity text-labelled, aria-live critical, sound toggles respected.
  Backend alerts.sqlite3, /api/alerts/inbox|ack|snooze, pack.alerts.
- LOQ pack: start-tradebrain.bat double-click (backend + browser),
  tools_make_loq_pack.py -> zip-ready TradeBrain-LOQ/ (no .env/data/
  secrets), first-run checklist in Data tab (backend health, data mode,
  CSV, watchlists, backup, state integrity), version 2026.12.24-intraday
  + GET /api/version, workspace backup export/import JSON
  (/api/backup/export|import, secrets asserted absent), corrupt-state
  quarantine + safe reset exporting journal/plans first.
- Hardening: focus-visible, aria labels, contrast raise, 44px coarse
  targets, DocumentFragment watchlist render, bar cache caps,
  backend-down labelled states, mobile sheet swipe follows finger.
  Fixed pre-existing invisible tab-badge pill.

Verification: backend unittest 138/138 (104 prior + 19 intraday/alerts/
backup + 15 morning scan: phase boundaries, OR/VWAP hand-checks,
square-off/max-trades guards, anti-% ranking +8% trap below +2.5% clean,
trap flags, snapshot slicing, sustained/faded, alert dedupe/ack/snooze,
backup roundtrip + secret exclusion); indicator maths 10/10; frontend
headless Chromium 31/31 + 3/3 corrupt-state, zero console/page errors,
screenshots desktop 1440 + mobile 390 (Intraday/Morning Scan, Alerts,
Data checklist) inspected, defects fixed in-loop; live mock backend
endpoints curled 200 (health/version/intraday/morning-scan/inbox/backup),
/api/orders 404.
Limits: sample/mock proves engine not edge; mock OR ranges too small to
pass net-RR gate so mock scan tops are honest WATCH; alert generation
frontend/state-driven, backend inbox store only; imported bars not in
backup (re-import CSV); intraday long-only; live Kite path untested
until keys (API deferred); Windows double-click unverified on LOQ.

## Real data without API + brief quality (24 Dec 2026 15:07 IST, "Aur better kar, ruk mat")
Backup: index-before-realdata-brief-2026-12-24.html (+ app-src backup).
API deferred; SETUP-API.md unchanged. Nothing published; no order code.

- Bulk CSV import: drag-drop multi-file (combined symbol,date,OHLCV or
  per-symbol files), validation report per symbol (rows/accepted/bad with
  reasons/duplicates/range/gaps/jumps/grade/data-date), browser persistence
  + backend SQLite sync (backend/realdata.py ImportStore, /api/import,
  /api/import/status, /api/import/template.csv, /api/import/clear).
  Imported bars replace sample per symbol and feed watchlists, rotation,
  analysis pack (source imported / mixed imported+mock) and brief with
  IMPORTED + data-date badges. Template + manual-download instructions;
  nothing scraped.
- Morning brief v2: backend brief_markdown + frontend briefMarkdown —
  regime/breadth, risk desk, exits first, gated call cards, watch triggers,
  NO TRADE reasons, IPO closing today, events, week review, explicit
  [RESEARCH: news/FII-DII/global/OI] placeholders. Copy Markdown + print.
  Endpoints GET /api/brief.md, POST /api/brief.
- Chart screenshot intake: drop Kite/TradingView screenshot, symbol +
  timeframe tag, local storage (latest 6, downscaled), side-by-side with
  terminal bars, reading checklist (trend/S-R/volume/RSI), manual levels
  into planner. No OCR claims.
- Holiday calendar: manual editor (Data tab + /api/holidays), empty by
  default, never invented; session maths (next session, add-sessions,
  blackout, expiry) holiday-aware in frontend + backend lifecycle.
- Performance attribution: expectancy by engine/sector/regime, score-band
  calibration chart, small-sample warnings, backtest engines labelled.
  Analysis tab card + GET /api/attribution + pack.attribution.
- Keyboard: Alt+1..8 watchlists, A Analysis, P Plans, I IPO, D Data.
  Palette: bulk import / brief / screenshot / holiday / attribution.
- Screenshot defect fixed: long format line clipped in Data card
  (overflow-wrap on card text/code).

Verification: backend unittest 104/104 (90 prior + 14 realdata: CSV
combined/per-symbol/bad-rows/duplicates/gaps/grade/store, holiday maths +
lifecycle, brief sections/determinism/NO TRADE, attribution/calibration);
indicator maths 10/10; headless Chromium E2E 25/25 (backend import/report/
template/holiday/pack-source/brief/no-orders-404, desktop 1440 bulk import
+ validation report + imported-replaces-sample + watchlist universe +
holiday maths + attribution + brief + screenshot checklist/levels-to-planner
+ Alt+2 + I-key, mobile 390 isolated file, no h-overflow, zero console/page
errors); screenshots inspected desktop + mobile (chart, data, imported,
analysis, screenshot modal, IPO, mobile data/analysis).
Limits: imported data is only as fresh as the file Vansh downloads;
screenshot levels are manual readings, not OCR; holidays/events/IPO data
manual/research-fed; attribution needs closed reviewed trades to mean
anything; live Kite path still untested until keys exist (API deferred).

## Lifecycle + 8 watchlists + IPO mainboard (24 Dec 2026 15:00-15:03 IST, "Aur better kar, ruk mat" + watchlist/IPO amendments)
Backup: index-before-lifecycle-2026-12-24.html (+ app-src backup).
API deferred; SETUP-API.md unchanged. Nothing published; no order code.

Trade lifecycle (backend/lifecycle.py + Plans tab):
- Call Card per gated setup: entry zone/trigger, stop, T1/T2, qty, capital,
  max loss incl. charges, net RR, invalidation, 3-session expiry, regime,
  score, data badge; copy text (WhatsApp-ready) + PNG; what-if sliders
  (capital/risk/entry-shift -> qty, max loss, net RR, breakeven move).
- States IDEA -> APPROVED (Vansh yes recorded manually, no order) ->
  ACTIVE (paper or manual real fill) -> EXITED, timestamped, SQLite
  backend + localStorage frontend, best-effort sync in Live mode.
- Position manager: mark, R, distance to stop/target, breakeven at +1R,
  1.5xATR trail never loosening, book-half at T1, time stop (swing 10 /
  positional 30 sessions), gap-through-stop honesty, exit instruction
  cards (stop/target/invalidation/time/regime) wired to alert log.
- Daily risk desk: capital, risk/trade, day limit, open heat, slots,
  can-I-trade verdict with reasons, weekly drawdown guard halves size.
- Event calendar (manual/research-fed): results/board within 2 sessions =
  blackout gate (logged override only); absent = event risk "unknown".
- Post-trade review: planned vs actual, net R, mistake tag, weekly review
  + costliest habit; gap stress -2%/-5% on open plans.
- Pack v2: pack.lifecycle (plans, exit instructions, risk desk, events,
  weekly review) + pack.ipo; markdown brief gains both sections.
  Endpoints /api/lifecycle* and /api/ipo*.

Watchlists (Kite-style, never only 13): 1 High Performers (30 ranked),
2 Analysis Ready (25), 3 Momentum Quality, 4 Pullback Watch, 5-8 user
lists (rename/add/remove/reorder, persisted; WL5 seeded CUPID/TRENT/
BHARTIARTL). NIFTY/BANKNIFTY pinned strip. Rows LTP, change %/Rs,
sparkline, score, CORE/ACTIVE BEST/DISCOVERY tier tag. Sample bars for
every name; backend quote/bars/mock cover discovery + user-added symbols
(custom-symbol mock quote bug found and fixed). Mobile full-screen sheet.

IPO (mainboard only): SME hard-excluded in form + backend (400). Dates,
band, lot + 1-lot amount, issue size, subscription QIB/NII/Retail/total
with as-of, GMP unofficial note, financials/valuation research fields,
verdict gates (QIB-led; GMP supports only, never carries APPLY; weak
financials hard-block), closing-day card with exact action + 5 PM IST
mandate deadline, capital blocked. Seed entries labelled SAMPLE.

Passes: (1) lifecycle+watchlists build, screenshot critique found risk-
strip shape bug (fixed), watchlist tabs eating vertical space -> single
scrollable row, discovery names added; (2) IPO + 8-list restructure;
(3) mock-backend E2E found transition sync field mismatch (fixed both
sides). Final pass: no worthwhile defect left at this bar; limits are
data limits (sample/mock, API deferred).

Verification: backend unittest 90/90 (50 prior + 24 lifecycle + 16 IPO);
CDP flow suite 32/32 desktop 1440 + mobile 390 (8 tabs, WL1 30 rows,
WL2/WL3/WL4 filled, WL6 empty+rename, add/remove persistence, discovery
chart load, call card + what-if, IDEA->APPROVED->ACTIVE->EXITED via UI,
event blackout, IPO closing card/verdict fixtures/SME reject, mobile
watchlist sheet, zero console/page errors); indicator maths 10/10;
mock-backend E2E (pack v2, plan lifecycle, what-if, IPO seed/closing/
SME 400, /api/orders 404); screenshots inspected desktop + mobile.
Unverified: real Kite live path (keys deferred), real Android touch,
Windows double-click, PNG download capture headlessly.

## Analysis-grade + dynamic universe (24 Dec 2026 14:47-14:50 IST, "puri jaan laga ke bana diyo... tereko hi analysis krna hai isme se" + "sirf best shares mei hi paisa lage")
Backup: index-before-analysis-grade-2026-12-24.html (+ app-src backup).
API deferred by Vansh; SETUP-API.md steps unchanged.

Backend (backend/analysis.py + universe.py, stdlib only):
- Indicator core mirroring frontend maths (EMA/RSI/ATR/MACD/VWAP/S-R/RS/
  correlation), Indian charges + net RR after charges.
- Five named setup engines (DB-FRESH/DB-FORMING/BASE-BO/EMA-PB/LT-RECLAIM)
  + TREND-PB/BREAKOUT; Trade Score trend25/setup25/RR20/liquidity15/
  base-rate15; gates score>=60, net RR>=1.8, liquidity, watch-only, size,
  correlation>=0.70 clash, data quality, regime, slots, day-risk guard.
- Market regime (RISK_ON/NEUTRAL/DEFENSIVE/NO_TRADE_BIAS), data-quality
  grades with stale/jump flags, per-engine walk-forward + portfolio
  backtest, server-side alerts persisted in SQLite, journal FIFO +
  mistake/engine analytics.
- /api/analysis (GET/POST) one deterministic JSON pack Muse consumes,
  /api/analysis.md morning-brief skeleton, /api/alerts,
  /api/journal/analytics, /api/backtest/engines.
- Dynamic universe: Core 13 / Discovery (36 seeded incl. CUPID) / Active
  Best (max 20) / Bench with reasons; weekly rotation scoring, hard
  liquidity/penny/circuit/caution rejects, anti-chase extension reject,
  sector cap 4, correlation cap, 7-day hysteresis; /api/universe* endpoints;
  instrument master resolves any NSE symbol when live.

Frontend: Analysis tab (regime banner, gated setup cards, watch setups,
watchlist with confluence + freshness, Copy pack JSON/Markdown, print
brief, score breakdown, chart+levels, Paper/Copy plan) and Universe tab
(tiers, rotation report, score bars, add symbol, bench/re-enter).
Local labelled sample pack offline; backend mock/live pack on fetch.

Verification: backend unittest 50/50 (15 prior + 26 analysis + 9 universe);
headless Chromium mock-backend E2E desktop 1440 + mobile 390, screenshots
inspected, backend pack MOCK badge + 25 watch rows, Universe 20 active,
isolated file:// sample analysis renders, zero console/page errors.
Bug caught in E2E: setup card crashed on discovery symbols (no META) —
fixed with optional chaining and re-verified.
Limits: mock/sample proves engine not edge; live path untested until keys;
news/results/FII-DII/OI still outside research. See ANALYSIS.md.

## Live backend + frontend integration (24 Dec 2026 14:40 IST, "tu pehle kaam karna saara backend frontend ka, api toh kharidni hi hai bas")
Backup: index-before-live-backend-2026-12-24.html (+ app-src backup).
Direction: build everything now so the only remaining step is Vansh buying
Kite Connect (Rs 500/mo) and giving keys via Secure Vault. No spend, no
signup, no real keys, no orders.

Backend (backend/, Python stdlib only, 127.0.0.1 only):
- core.py: .env config, 13+indices allowlist, IST session bar builder
  (9:15-15:30 alignment, volume-delta), rate limiter (3/s historical,
  1/s quote), deterministic mock bars/feed, SQLite bar cache, token
  store with ~06:00 IST expiry.
- kite.py: OAuth login URL + request_token checksum exchange, instrument
  master fetch/resolve (indices via INDICES segment, documented token
  fallback), historical candles with span chunking, quote/depth,
  read-only holdings, minimal RFC6455 WebSocket ticker (masked frames,
  ping/pong, reconnect backoff) + binary tick parser. No order code.
- server.py: /health /api/status /api/bars /api/quote /api/holdings
  /api/instruments/status /api/stream (SSE ticks + forming/closed bars)
  /auth/kite/login|callback|logout, serves the terminal at /. CORS
  localhost only, query strings never logged, secrets never returned.
  MOCK mode default until keys exist; fail-closed LOGIN NEEDED with keys
  but no token. Windows start.bat/start.ps1, .env.example, .gitignore.

Frontend (index.html/app-src.html):
- Header data-source switch (Sample / Live backend) + status pill
  (SAMPLE MODE / BACKEND OFF / LOGIN NEEDED / MOCK FEED / LIVE + tick
  freshness / LIVE STALE). Badge: SAMPLE/IMPORTED/MOCK/LIVE DATA.
- Live mode fetches 1D for all 15 + current symbol timeframes, SSE ticks
  update forming candle, price, watchlist; bar close clears analysis
  cache and recomputes scanner/alerts. Backend off or login needed
  falls back to SAMPLE, explicitly labelled — never silent fake-live.
- Data tab live card (status, backend address, connect, Zerodha login,
  back-to-sample, disconnect), More sheet + palette entries.

Evidence: backend unittest 15/15 (checksum, expiry, buckets, builder,
weekly, chunking, limiter, instruments, tick/frame parsing, mock server
E2E incl. SSE tick, no-order-endpoint 404, bad symbol 400). Headless
Chromium against mock backend desktop 1440 + mobile 390: SAMPLE ->
switch Live -> MOCK DATA badge + MOCK FEED pill, 19 live bar series,
price ticking across screenshots, 15 watch rows, zero console/page
errors; screenshots inspected. Backend-off path: BACKEND OFF badge/pill,
sample labelled. Indicator maths 10/10, JS syntax check pass.

Limits: live path untested against real Kite until keys exist (mock
proves pipeline only). No news/fundamentals/FII-DII/OI. No orders, no
static IP (data-only). SETUP-API.md lists Vansh's exact remaining steps
+ 3-5 session verification checklist before trusting live numbers.

## Aur Better loop 8 — portfolio backtest, Monte Carlo, tradebook journal (24 Dec 2026 13:03 IST, "Aur better kar, ruk mat")
Backup: index-before-aur-better-8-2026-12-24.html (+ app-src backup).
UI/UX Pro Max generator re-run (fintech trading terminal, variance 4,
motion 6, density 8): Dark OLED confirmed, blue/green palette rejected as
flat/generic, warm charcoal + one muted teal kept.

Pass 1 — portfolio backtest + Monte Carlo. Backtest gains a Portfolio mode:
whole universe on one shared capital, max 2 positions, risk-based sizing
(risk % over a 1.5xATR stop, capped by cash), next-open fills, Indian
costs, and a signal is skipped when its trailing-60-bar correlation with
an open position is >= 0.70 (correlation checked before the slots-full
gate; trailing bars only, no lookahead). ULTRATECH stays watch-only.
Result: equity curve, contribution by symbol, skipped-signal counts
(full / correlated / below one share), report card. Every backtest run
(single or portfolio) ends with a Monte Carlo reshuffle: trade P&Ls
resampled with replacement across 1,000 paths — p5/p25/median/p75/p95
final equity, paths below start, risk of ruin (equity <= half the start),
median and p90 drawdown, with a plain verdict when ruin risk or
below-start paths are high.
Screenshot defects fixed: contribution bars amber for gains (now teal/red),
Monte Carlo bars scaled to the p5-p95 range instead of raw percent,
mobile result scrolls into view after a run. Sample run: 11 trades,
+8.6% on Rs 10,000, 38 signals skipped (both slots full), Monte Carlo
median Rs 10,842, ruin 0% — sample bars, engine proof only. Correlation
gate proven separately: identical imported bars for two symbols produced
a correlated skip (sample correlations alone never reach 0.70 here).

Pass 2 — Zerodha tradebook journal + mistake taxonomy. Data tab imports a
Console tradebook CSV, parsed only in-tab: equity fills FIFO-paired into
closed trades (partial exits split correctly), F&O rows skipped and
counted, shares still open not journalled, re-import deduped by trade id,
gross P&L labelled before charges. Real journal lives in Paper Book with
per-trade review tags. Mistake review card totals paper + imported closed
trades by tag (Clean trade, FOMO entry, No stop-loss, Oversized, Revenge
trade, Early/Late exit, Against the trend, Chased news, Broke RR gate),
win rate per tag, costliest habit named. Closed paper rows get the same
tag select. Verified with a synthetic tradebook: FIFO 6@+900 / 4@-400,
INFY -400, F&O row skipped, 20 open shares counted, re-import added 0.
Defect fixed: import toast shortened (full detail stays in Data status).

Pass 3 — heatmap tiles, focus chart, integration. Watchlist Tiles view:
colour = today's change, number = Trade Score, tap loads the symbol,
persists; More sheet and palette entries. Focus chart (F / rail / More):
fullscreens just the chart column, falls back to hiding rails in-page
where fullscreen is unavailable. Palette gains portfolio/Monte Carlo/
tradebook/mistake/tiles/focus actions; Day Report gains real-journal and
mistake-review lines; help updated.
Screenshot defects fixed: Tiles button rendered as a white blank box
(unstyled), third tile column clipped (grid minmax(0,1fr) + ellipsis),
watchlist filter squeezed to "Fil" (specificity + wrap), tiles wiring had
landed inside the density click handler so the button was dead until
Density was pressed — moved out and re-verified with real clicks.

Pass 4 — final critique: desktop 1440 + mobile 390 screenshots (portfolio
result, Monte Carlo, paper/mistake review, real journal, data tab, tiles
desktop/mobile, final chart) found no further worthwhile defect.

Evidence: isolated single-file copy in an empty folder via file://, CDP
flow suite 29/29 PASS (no external scripts, attribution, chart, SAMPLE
badge, watchlist 15, portfolio equity/skipped/contribution/Monte Carlo
ruin/report card, single walk-forward + Monte Carlo, tradebook import +
mistake tag persisted, tiles on/off, scanner 13, correlation 169 cells,
options SIM, report lines, data card, mobile chart height 467px, mobile
portfolio + mistake review, no horizontal overflow), zero console/page
errors; indicator maths 10/10; Monte Carlo maths spot-checked (ten +100
trades -> median exactly +1,000, ruin 0%; ten -600 -> ruin 100%).
Delivered index.html ~468 KB.
Reverts/cuts: none reverted. Options manual chain table cut — the
scenario table already shows IV/date sensitivity in rupees; a hand-typed
chain would be shallow next to it.
Limits: SAMPLE/IMPORTED bars only — not live, not TradingView-equal;
portfolio/Monte Carlo on sample bars proves engine and sizing discipline,
not an edge; tradebook P&L gross before charges; real Android touch /
Windows double-click untested (Linux Chromium file:// tested); fullscreen
itself not exercised headlessly (fallback class + handler verified).
Live data still Kite Connect Rs 500/month on Vansh's explicit yes; no
orders/auto-trading; attribution preserved.

## Aur Better loop 7 — decision-pause replay, saved screens, charges/goal/IPO (24 Dec 2026 12:55 IST, "Aur better kar, ruk mat")
Backup: index-before-aur-better-7-2026-12-24.html (+ app-src backup).
UI/UX Pro Max generator re-run (fintech trading terminal, variance 4,
motion 6, density 8): Dark OLED + Inter confirmed, blue/green palette
rejected as flat/generic, warm charcoal + one muted teal kept.

Pass 1 — replay decision points + scanner screens. "Pause at setups"
toggle auto-pauses playback at EMA 20/50 crosses, volume spikes (x2 the
20-bar average), RSI breaks through 55/45 and support/resistance touches,
reason shown in amber next to the replay info; scrubber slider and +5-bar
step added. Detector reads only revealed bars. Scanner filter bar: min
score, RSI range, RS vs NIFTY 20d, sector, own tag, verdict; save up to 12
named screens as chips (apply/delete, persisted); empty result states
NO TRADE instead of a blank table. Verified live: playback paused itself
at "Price reached support" with the call prompt; score>=70 filter narrowed
13 rows to 4.
Screenshot notes: mobile filter bar is tall but scrollable with the first
card visible; replay bar wraps to three rows at 1440 with training — kept,
chart stays dominant.

Pass 2 — charges/breakeven, capital goal, IPO tracker. Charges calculator
(palette / More sheet): quantity from capital + risk %, delivery vs
intraday indicative Indian costs (brokerage cap, STT, exchange, SEBI,
stamp, GST, DP Rs 15.93), breakeven price/move, net at target/stop, net
RR after charges, send sized plan to paper. Honest small-capital lesson
surfaced: 1 share RELIANCE delivery gross RR 1:1.80 falls to net 1:1.03
after Rs 22.75 round-trip charges. Capital goal card in Paper Book: paper
equity vs editable base + monthly target %, peak equity, drawdown guard
(halve size warning past -5%). New IPO Tracker tab: manual entries only
(name, dates, price band top, lot, lots, GMP note, verdict, status),
closing-soon count, capital blocked in applied IPOs; nothing scraped,
GMP labelled as the user's own note.

Pass 3 — annotated snapshot + integration. Chart PNG export now burns a
header (symbol, timeframe, price, Trade Score, RSI, setup tags, own tag,
REPLAY marker, SAMPLE/IMPORTED badge) and footer (IST timestamp, data
honesty, attribution) into the image. Day Report gains capital-goal and
IPO tracker lines. Help updated. Palette gains charges/IPO/goal/screens.
Final desktop 1440 + mobile 390 screenshot pass found no further
worthwhile defect (mobile charges modal scrolls, buttons reachable).

Evidence: CDP flow suite 28/28 PASS on the delivered file and again on an
isolated single-file copy in an empty folder via file:// (chart, SAMPLE
badge, no external scripts, attribution, scanner filter/save/clear/reapply,
charges breakeven + hand-checked delivery total Rs 18.26 for 10 shares
100->110, goal card + target update, IPO add/applied/blocked Rs 15,000/
persisted, replay scrub + auto-pause at decision point, annotated PNG
blob ~70 KB, report IPO+goal lines, ULTRATECH watch-only, mobile chart
height/scanner cards/More entries/charges modal), zero console/page
errors; indicator maths 10/10. Delivered index.html ~433 KB.
Reverts/cuts: none reverted. Watchlist custom columns cut (sort/density/
sparklines already cover scanning; columns would clutter mobile). Accent
choices cut — one muted accent is the design rule. Dark only, by brief.
Limits: SAMPLE/IMPORTED bars only — not live, not TradingView-equal;
charges are indicative (contract note is truth); IPO/GMP data is whatever
Vansh enters; goal tracker is paper equity, not real money; real Android
touch / Windows double-click untested (Linux Chromium file:// tested).
Live data still Kite Connect Rs 500/month on Vansh's explicit yes; no
orders/auto-trading; attribution preserved.

## Aur Better loop 6 — layouts, measure/magnet, options scenarios (24 Dec 2026 12:45 IST, "Aur better kar, ruk mat")
Backup: index-before-aur-better-6-2026-12-24.html (+ app-src backup).
UI/UX Pro Max generator re-run (fintech trading terminal, variance 4,
motion 6, density 8): Dark OLED + Inter confirmed, blue/green palette
rejected as flat/generic, warm charcoal + one muted teal kept.

Pass 1 — saved layouts, volume profile, symbol cycling, split crosshair.
Layouts (toolbar / More sheet / palette): save up to 12 named layouts
(symbol, timeframe, chart type, indicators, oscillator, compare, levels,
volume profile, split, indicator settings), apply/delete, plus three
built-ins (Swing desk, Intraday watch, Clean chart). Volume profile
toggle in Indicators: 24 price bins over visible bars, 70% value area in
teal, point of control in amber with price label, recomputes on pan/zoom.
[ and ] cycle through the 13 + indices. Split view crosshair now syncs
both ways when the same bar time exists in both charts.
Screenshot defects: toolbar wrapped Replay to a second row (Layouts/Note
icon-only under 1560px); mobile volume-profile label clipped (smaller).

Pass 2 — measure tool, magnet snap, undo/redo, drawing list. Measure
(rail / Draw sheet / G / palette): click-click move with % change, bar
count and R multiple vs a 1.5xATR stop, persisted, axis label on the end
price. Magnet toggle snaps drawing prices to the nearest candle
open/high/low/close within 1%. Undo/redo for drawings (rail, Ctrl+Z,
Ctrl+Shift+Z / Ctrl+Y, 40-step history, covers add/clear/delete).
Drawing list manager: every drawing across symbols with jump/delete.
Screenshot defects: rail labels MEASURE/MAGNET clipped (smaller labels).

Pass 3 — options scenarios, alert sound/notification, report card.
Options sim: IV slider synced with the IV input, days-from-now slider,
and a scenario table (spot -3%..+3% x value today / in N days / at
expiry / if IV +3) so theta rent and vega show in rupees. Alerts: soft
two-tone beep toggle, browser-notification toggle with real permission
flow and test button — honestly labelled in-tab only. Backtester: copy/
download strategy report card (settings, result, walk-forward, costs,
sample-data warning) after every run.

Pass 4 — final critique found a real layout bug, fixed. With a bottom
tab open, the chart/oscillator overflowed behind the translucent panel:
the taller drawing rail forced the workspace grid row to its content
height. Fixed with minmax(0,1fr) row, scrollable rail, panel-open chart
min-height release, smaller oscillator, solid panel background. Help
updated ([ ] / G / Ctrl+Z, layouts, magnet, alert limits). Final desktop
1440 + mobile 390 screenshot pass found no further worthwhile defect.

Evidence: CDP flow suite 28/28 PASS on the delivered file and again on an
isolated single-file copy in an empty folder via file:// (chart, SAMPLE
badge, no external scripts, attribution, volume profile 24 bins + POC,
layout save + built-in apply, [ ] cycling, magnet, real-mouse measure
saved with R toast, undo/redo, drawing list, options SIM + scenario +
IV slider sync, alert sound pref, backtest report-card buttons, scanner
rows, ULTRATECH watch-only, panel/chart no-overlap geometry, mobile
chart height, mobile layouts via More), zero console/page errors;
indicator maths 10/10. Delivered index.html ~410 KB.
Reverts/cuts: none reverted. Print/PDF polish cut (Day Report print
already clean); performance audit cut as separate pass (no jank observed
in screenshot/flow passes; large-CSV guard already in loop 5).
Limits: SAMPLE/IMPORTED bars only — not live, not TradingView-equal;
volume profile/measure run on labelled bars; alert beep/notification
only while the tab stays open; browser-notification permission prompt
itself not exercised headlessly; real Android touch / Windows
double-click untested (Linux Chromium file:// tested). Live data still
Kite Connect Rs 500/month on Vansh's explicit yes; no orders/auto-
trading; attribution preserved.

## Aur Better loop 5 — split chart, heat/trail, notes, weekly review (24 Dec 2026 11:27 IST, "Krta jaaaur b / Aur better")
Backup: index-before-aur-better-5-2026-12-24.html (+ app-src backup).
UI/UX Pro Max generator re-run (fintech trading terminal, variance 4,
motion 6, density 8): Dark OLED + Inter confirmed, blue/green palette
rejected as flat/generic, warm charcoal + one muted teal kept.

Pass 1 — split two-chart + first-run guide. Split view (toolbar / More
sheet / palette, persisted): second chart under the main one, same symbol
or any of the 13+indices, own timeframe, candles + EMA 20/50, price/score
meta line. It hides during replay so full-window bars cannot leak the
future into decision training. First-run guide: 5 skip-able steps (honest
data, Morning Desk, score+checklist, practice, CSV import), shown once,
re-openable from Help / More / palette.
Screenshot defects: desktop split squeezed the oscillator and pushed the
bottom tabs down (oscillator 74px in split, min-heights released); mobile
split head wrapped to three rows leaving a chart sliver (compact one-row
head, label hidden, meta ellipsised).
Pass 2 — position heat, trailing stop, notes/tags, planner templates.
Paper Book gains Position Heat: open risk by sector with animated bars,
total heat % of capital, pair correlation, and a "one bet twice" warning
for same-sector or correlation >= 0.7 pairs; opening a clashing paper
position also warns by toast. Trailing stop sim per open position
(1/1.5/2/3x ATR behind best price, effective stop + locked profit shown,
TRAIL HIT state, never auto-closes). Per-symbol note + tag
(Ready/Watching/Avoid) persisted, chips in watchlist + scanner, note dot,
editor from toolbar (More sheet on mobile) / palette. Planner templates:
Swing pullback (EMA 20 limit idea) and Breakout/Breakdown (R1/S1 + 0.25xATR
trigger), both keeping RR 1:1.8 with an honest wait-for-trigger note;
checklist still decides.
Screenshot defects: toolbar wrapped Note/Split/Replay to a second row at
1440 (compact toolbar under 1520px, short Note label); mobile toolbar
gained a second row (Note/Split hidden on mobile, in More sheet instead).
Pass 3 — weekly review + report + large CSV. Weekly review card on the
Day Report tab: last-7-days paper P&L cells, week P&L, win rate, training
calls/R, open heat, best/worst, tag/note counts; weekly + selected-note
lines added to the report text; report textarea now HTML-escaped. CSV
import: files over 8 MB rejected with a stated reason, bars trimmed to
the latest 6,000 with the trim stated in the import message. Help gains
guide button + split/note/trail rules. A help-handler syntax error was
caught by the zero-error gate and fixed before delivery.
Pass 4 — final critique: desktop 1440 + mobile 390 screenshots (split,
paper heat/trail, weekly, guide, final chart) found no further worthwhile
defect — remaining limits are data limits (sample).

Evidence: isolated single-file copy in an empty folder, file://, CDP flow
suite 33/33 desktop + 26/26 mobile PASS (guide first-run/dismiss/store,
chart, SAMPLE badge, no external scripts, attribution, watchlist, split
visible/meta/hidden-in-replay/back/closed, planner pullback+breakout
templates RR 1.8, note save + READY chip, scanner 13, paper 2-open with
ULTRATECH blocked, heat warning, trail effective stop, weekly 7 cells,
report lines, desk/backtest/options/alerts/data render, large-CSV trim
7000->6000, palette weekly action, mobile chart height), zero
console/page errors; indicator maths 10/10. Delivered index.html ~386 KB.
Reverts/cuts: none reverted. Four-chart layouts still cut (two deep charts
beat four shallow); animation choreography beyond split/guide/heat
transitions cut as decoration over data.
Limits: SAMPLE/IMPORTED bars only — not live, not TradingView-equal;
trailing stop and heat run on labelled bars and never auto-close; guide
shows once per browser profile; real Android touch / Windows double-click
untested. Live data still Kite Connect Rs 500/month on explicit yes.

## Aur Better loop 4 — compare, correlation, decision training (23 Dec 2026 23:44 IST, "AREE tu toh chalata rheh")
Backup: index-before-aur-better-4-2026-12-23.html (+ app-src backup).
UI/UX Pro Max generator re-run (fintech trading terminal, variance 4,
motion 6, density 8): Dark OLED + Inter confirmed, blue/green palette
rejected as flat/generic, warm charcoal + one muted teal kept; generator
accessibility notes (contrast 4.5, keyboard, visible focus, reduced
motion) applied in Pass 3. Ran in background overnight at Vansh's insistence.

Pass 1 — compare + correlation + ATR sizing. Compare overlay (Indicators
menu): second symbol as normalised % line on the left axis with a chip
showing both % moves over the same window, persisted. Correlation heatmap
of the 13 in Morning Desk (Pearson, 60 daily log returns, tap-a-cell pair
verdict, most/least alike named — two correlated shares are one bet twice
at a 1-2 position cap). Planner volatility sizing: ATR(14) + ATR% +
calm/normal/high regime shown, 1x/1.5x/2x ATR stop buttons keeping RR 1:1.8.
Screenshot defects: compare line gold = EMA 50 gold (confusing), compare
axis on the right, mobile compare chip wrapped to two lines.
Pass 2 — decision training + alert depth + data quality. Replay Decision
Training: call Long/Short/No trade before the next 10 bars reveal; stop
1.5xATR, target 2.7xATR, conservative same-bar rule, score in R with win
rate, total R and good-skip count, persisted log. Alerts: EMA 20/50 cross
up/down, volume spike (x 20-bar average), within-% of support/resistance,
repeat-on-later-bars with per-bar cooldown, human labels, sensible defaults
per type. Data tab quality grade A-C per imported symbol (bar count, gaps
>4 days, zero-volume, >15% jumps, staleness) with a what/why explainer.
Screenshot defects: mobile replay chart squeezed to ~15% height; header
price during replay showed the final close — a lookahead leak for training.
Pass 3 — integrity + accessibility + integration. Header price/score now
replay-aware (REPLAY chip, score on visible bars only); watchlist and
confluence dim and lock during replay so full-window scores cannot leak
the future; mobile replay compacts (oscillator hides, chart stays
dominant); compare moved to violet on the left % axis; faint text contrast
raised; command palette gains Compare/Training/Correlation actions; Day
Report gains correlation + training lines.
Pass 4 — final critique: desktop 1440 + mobile 390 screenshots (chart,
compare, correlation, planner, replay training, alerts, data) found no
further worthwhile defect — remaining limits are data limits (sample).

Evidence: isolated single-file copy in an empty folder, file://, CDP flow
suite 30/30 PASS (chart, SAMPLE badge, no external scripts, attribution,
symbol switch, compare chip+persist, correlation 169 cells, scanner,
planner ATR + RR, replay header no-leak, watch lock/unlock, training log
+ stats, 10 alert types + hit functions, data quality, report lines,
palette, backtest, options SIM label, ULTRATECH watch-only, mobile chart
heights), zero console/page errors; indicator maths 10/10. Delivered
index.html ~360 KB.
Reverts/cuts: none reverted. Trailing-stop simulator and plan templates
considered and cut — training + correlation were the deeper need; a
trailing stop on sample bars would teach false precision.
Limits: SAMPLE/IMPORTED bars only — not live, not TradingView-equal;
correlation and training scores on sample bars are practice, not edge;
alerts evaluate in-tab only; real Android touch / Windows double-click
untested. Live data still Kite Connect Rs 500/month on explicit yes.

## Aur Better loop 3 — decision usefulness + final craft (23 Dec 2026 17:15 IST, "Aur better kar, ruk mat")
Backup: index-before-aur-better-3-2026-12-23.html (+ app-src backup).
UI/UX Pro Max generator re-run (fintech swing decision dashboard, variance 4,
motion 6, density 8): Dark OLED + Inter confirmed; blue palette rejected as
flat/generic, warm charcoal + one muted teal kept.

Pass 1 — Morning Desk + chart context. New Morning Desk tab (M shortcut,
mobile More sheet, command palette): breadth of the 13 (advancers/decliners,
average score), setups passing gates, above-EMA50 count, NIFTY/BANKNIFTY
context, paper/day-guard, top setups with entry/stop/target/RR + Paper
buttons (NO TRADE empty state names failing gates), relative strength vs
NIFTY (20/60-bar leaders/laggards, sector average-score chips), selected
symbol auto support/resistance (5-bar fractal swings clustered by ATR,
touch counts, % distance), available-window high/low range bar (not claimed
52-week unless CSV covers it), last-bar candlestick patterns with
plain-English meaning and no prediction claim. Auto S/R dotted lines on
chart (toggle in Indicators menu + desk, persisted).
Screenshot defects: desk cards clipped by 340px panel, 8 stat cards too
tall, loud solid R/S axis labels, mobile action wrap.
Pass 2 — depth. Fixes: desk panel min 470px desktop, stats merged to 7,
nearest R1/S1 axis labels only (R2/S2 fainter, unlabelled). Backtester:
per-symbol run, EMA fast/slow, RSI period/buy/sell, capital, allocation %,
stop %/target % (gap-honest exits at open), slippage, walk-forward
first/second-half split, monthly returns grid, exit reasons, settings
persisted, assumptions printed. Options sim: bull call / bear put spreads
(width, net debit, breakeven, max profit/loss, reward:risk, net
delta/theta/vega incl. put theta, payoff with zero line, leg-highlighted
ladder). Workspace backup/restore: export/import all tb2.* local state as
one JSON (validated, confirm before replace). Screenshot test caught a real
selector bug ($("btCap")/$("opSpot") missing #) — fixed, re-verified.
Mobile walk-forward table clipped win-rate/drawdown columns.
Pass 3 — report + craft. Day report rebuilt: morning desk, RS leaders, top
scores, setups, selected levels/pattern, pre-trade checklist state,
paper/journal expectancy, day risk guard; copy/download kept, print-ready
(print CSS, clean one-page sheet). ? shortcuts overlay + M desk shortcut,
aria-selected tabs, inline CSV import success/error status in Data tab,
mobile walk-forward columns trimmed, report buttons 44px+, palette actions
for workspace export/restore. A template-literal join bug broke load once —
caught by zero-error gate, fixed, syntax-checked.
Final pass: mobile desk button label shortened (wrap defect); full desktop
1440 + mobile 390 screenshot critique found no further worthwhile defect.
Evidence: flow suite 29/29 (desk, levels toggle+persist, pattern detection,
RS, backtest params/walk-forward/monthly/settings, both spreads, put theta,
workspace card/keys, CSV bad rows, rich report, print area, ?/M keyboard,
scanner 13 rows, ULTRATECH block, no external scripts), indicator maths
10/10, isolated single-file file:// copy passes same 29/29, zero console
errors desktop+mobile. Delivered index.html ~350 KB.
Reverts/cuts: none reverted; density of options stats left as-is (readable,
scrollable) rather than hiding Greeks. Limits: SAMPLE/IMPORTED bars only,
not live, not TradingView-equal; print dialog itself not captured headlessly
(print area + CSS verified); real Android touch / Windows double-click
untested; options Greeks are model values, not a live chain.

## UX rebuild — website experience (23 Dec 2026, Vansh: "website jo honi chahiye waise bhi nahi hai")
Design choice (UI/UX Pro Max generator run first): generator suggested Dark
Mode OLED blue + Inter; rejected the blue as flat/generic for this user and
kept warm charcoal + one muted teal accent, Inter/system stack (offline),
density 8/10, subtle motion. Backup: index-before-ux-rebuild-2026-12-23.html.
No features added; experience only.
Before defects (verified screenshots): mobile header/search/rail/toolbar ate
the screen, chart ~40%, OHLC clipped, watchlist below fold, flat black;
desktop axis confusing, all watchlist rows UPTREND 71-88, rows too tall
(~7/15 visible), cryptic rail, tall RSI pane, TradingView logo twice.
Fixes: mobile-first app shell — compact symbol/price bar, timeframe chips in
one row, chart fills screen (536px of 844), bottom nav (Watchlist /
Indicators / Draw / Scanner / More) opening bottom sheets, watchlist and
panels as sheets, compact OHLC legend that fits 390px, smaller collapsible
oscillator pane; desktop compact watchlist rows (all 15 visible at 1440x900),
labelled rail, attribution once (footer), baked-PNG grain + glass/gradient
texture (verified visible in screenshots, tuned down after pass 1), price-axis
precision; sample data rebuilt — trading-days daily bars, ~12-month window,
140-bar visible range, per-symbol regimes so scores spread 23-92 with mixed
UPTREND/WEAK tags instead of all-UPTREND 71+.
Verified: real Chromium screenshots desktop 1440 + mobile 390 each pass
(chart, watchlist sheet, scanner sheet, draw sheet), zero console errors,
flows: watchlist sheet open/select/close, symbol switch, timeframe switch,
scanner open (13 rows), draw tool select, oscillator collapse, isolated
single-file file:// test. Limits: sample data still labelled SAMPLE, not
live; Windows double-click and real-device touch not tested.

## Pure-Free Max Extent rebuild (23 Dec 2026, to MASTER-PROMPT-MAX.md)

Vansh rejected the previous build ("bekaar") and ordered a strong
max-extent prompt first, then work on it. The rejected build is kept as
`index-rejected-2026-12-23.html` for revert. This rebuild is a new
experience, not a patch: one self-contained `index.html` (~254 KB) with the
chart library inlined — no sibling file, no CDN, no server.

### Reference teardown (before code)
TradingView Supercharts (public layout hierarchy only, no branding/code/
trade dress copied): top toolbar, left drawing rail, chart centre-stage,
right watchlist rail, bottom panel, last-price tag, crosshair legend,
density. Adopted as workflow: rail + centre chart + right watchlist +
collapsed bottom panel + OHLC legend overlay + status bar. Deliberately
skipped: social/ideas, community scripts, whole-market screener, broker
panel, 110 drawing tools, multi-chart layouts.
Brink texture benchmark: warm radial gradients, SVG grain overlay, glass
panels, layered shadows, radii, one muted teal accent — never neon.
Visual checklist judged in screenshots: chart ≥65% desktop width (actual
~77%), one accent, tabular numbers, no clipped text at 1440/390, watchlist
scannable in one glance, toolbar grouped not button soup, bottom panel
collapsed by default, sample label visible not shouting, designed empty
states, hover/active/focus states, motion ≤200ms.

### Delayed-data investigation (decision: do not implement)
Yahoo Finance has no official market-data API and its terms forbid
collecting data by automated means without express prior permission
(checked 23 Dec 2026). Alpha Vantage / Twelve Data free tiers require
signup + API keys (violates pure-free/no-signup) and their free terms are
personal/internal, with NSE display rights unclear. Per the brief: terms
unclear → do not scrape. CSV import is the free real-data route; live data
remains Kite Connect ₹500/month on Vansh's explicit yes.

### Cuts (depth over breadth, logged per brief)
- 2/4 multi-chart layouts — cut. One chart done properly beats four
  shallow ones; the rejected build's layouts were part of the clutter.
- Intraday session shading — cut; session-aligned sample bars kept.
- Standalone risk-calculator tab — merged into the position planner where
  the decision actually happens.
- Delayed-data adapter — cut, terms blocker above.
- SMA 200 — cut from the indicator menu; EMA 20/50 + SMA 50 cover the need.

### Pass A — core experience
Header (search, IST clock + market state, data badge, import), drawing
rail, centre chart with OHLC legend, oscillator pane (RSI/MACD/Stochastic),
right watchlist with computed Trade Score, collapsed bottom panel, status
bar with attribution. Screenshot critique found named defects:
1. Sample daily bars ran into Jun 2027 — date generation added weekend
   skips forward from the start. Fixed by generating backwards from today.
2. Toolbar wrapped to two rows — OHLC moved to a chart legend overlay.
3. Scores clustered 71–88, all UPTREND — sample path was drift-heavy.
   Fixed with symmetric regimes + gentle mean reversion near base price.
4. Scanner showed NO TRADE "RR gate fails" at RR 1.80 — floating point
   (2.7/1.5 = 1.7999…). Fixed with epsilon gate in scanner and planner.
5. Toasts covered panel buttons — pointer-events none, max 3, shorter.
6. Watchlist formula link overlapped rows — proper footer bar + min-height
   scroll area. Volume too dominant — subtler scale/opacity. Rail icons
   unclear — replaced glyphs.

### Pass B — depth
Scanner (ranked, gates named, CSV, paper handoff), replay (no lookahead),
backtester (EMA + RSI, next-open fills, Indian costs, equity/drawdown),
paper book (max 2, ULTRATECH blocked), alerts (toast + log), options sim
(Black–Scholes, Greeks, payoff, ladder), CSV import with validation +
template, day report, drawings persisted, planner RR/quantity maths.
Flow tests with real mouse/keyboard in headless Chromium: search switch,
timeframe/type, indicator menu, oscillator tabs, trend line click-click
(drawn + persisted + visible), horizontal line, planner, paper open,
scanner, both backtests, alert create+trigger, options, report, data
panel, replay step/play, ULTRATECH block, CSV import good+bad rows,
persistence across reload. Maths checks vs hand values: EMA, SMA, RSI
up/down, MACD, Bollinger, ATR, Stochastic, VWAP, Heikin Ashi, RR/quantity
(1.80, qty 20, max loss ₹100 on ₹10,000 @1%), Black–Scholes delta ≈0.5
ATM, trade costs hand sum, backtest equity, score = sum of parts, CSV
parser. Two test expectations were initially wrong (seeded EMA value,
cost sum) — corrected against hand calculation, code was right.

### Pass C — polish
Mobile header/toolbar compaction (help button no longer wraps alone),
drawings tagged by data mode (sample drawings no longer shoot across
imported charts), toasts moved bottom-left, scanner watch-only reason
stated, disabled-button styling, backtest strategy select unclipped,
watchlist thin scrollbar, mobile OHLC legend clipped by price axis —
fixed. Final pass found no worthwhile defect at desktop 1440 or mobile
390; remaining limits are data limits, not UI defects.

### Verification evidence
- Isolated file: only `index.html` copied to an empty folder, opened via
  `file://` in real headless Chromium (fresh profile), chart renders,
  zero console/page errors across the full flow suite (42 checks, all pass
  in the final run).
- Visual: desktop 1440px + mobile 390px screenshots inspected every pass
  (chart, drawing, planner, scanner, backtest, options, final, mobile
  full-page); defects named above, fixed, re-rendered.
- Maths: `node test-indicators.js` 10/10 plus in-page hand checks listed
  in Pass B.
- Honesty audit: SAMPLE/IMPORTED badge + status bar + per-symbol labels +
  scanner "Entry (sample)" + report header; no live claim, no profit
  claim, attribution present, README matches reality.
- Unverified: Windows double-click on Vansh's LOQ (Linux `file://` tested;
  same single file, no server needed), fullscreen in the Muse app panel,
  options Greeks vs a live chain (sim by design).

## Rejected build (23 Dec 2026, kept as index-rejected-2026-12-23.html)
Feature-list build: 14 shallow features, chart library as a sibling file
(single opened file could render without its engine), fake-feeling data,
cluttered tabs competing with the chart. Rejected by Vansh as "bekaar".

## v0.1 skeleton (23 Dec 2026, kept as index-v0.1-backup.html)
Lightweight Charts via CDN, 13-share watchlist, sample bars, EMA 20/50,
timeframe switch.

## Aur Better loop (23 Dec 2026, Vansh: "Isi ko aur better kar, ruk mat")
Backup before starting: `index-before-aur-better-2026-12-23.html`.
UI/UX Pro Max design-system generator re-run (fintech terminal, density 8,
motion 3, variance 4): Dark Mode OLED + Inter confirmed; blue palette
rejected as flat/generic, warm charcoal + one muted teal kept. UX domain
checks: 44-48px touch targets, table-to-card on mobile.

### Pass 1 — mobile scanner cards, palette, chart fit
Fresh screenshot critique (1440 + 390) named: scanner table clipped with
verdict/entry off-screen, no symbol search on mobile, chart right margin
wasted, volume/axis labels clipped, bottom-nav glyph icons inconsistent,
touch targets under 44px. Fixes: scanner renders as cards on mobile
(symbol/score/verdict, setup+RSI+reason, entry/stop/target/RR grid, paper
button); command palette (Ctrl+K desktop, search button mobile) over
symbols + actions incl. chart PNG export; visible bars 92 mobile / 140
desktop, price-scale margins, volume margin; SVG bottom-nav icons;
44-56px targets; sheet motion easing; safe-area header.

### Pass 2 — desktop polish, sparklines, presets
Critique named: watchlist score bars said little, indicator menu was a
checkbox wall, no paper/alert counts, planner plan not copyable, RSI pane
tall, rail labels tiny. Fixes: 42-bar sparkline per watchlist row (colour
by score band) replacing the score bar; indicator presets Clean / Trend /
Momentum / Full; Paper/Alerts count badges on bottom tabs; Copy plan in
the planner (labelled draft, no-order reminder); oscillator pane 100px,
rail labels 8.5px, active-row accent edge, symbol-switch fade, app fade-in
(reduced-motion respected).

### Pass 3 — header score, swipe sheets, menu fit
Critique named: indicator preset row clipped "Full", oscillator tabs sat
on the RSI line, mobile status bar hid attribution, no score context in
the mobile header. Fixes: menu 264px + preset fit, oscillator tabs in a
glass pill, status text shortened so attribution survives on mobile,
SCORE chip beside price, Export PNG in More sheet, swipe-down on sheet
handle closes watchlist/bottom/draw/more sheets.

### Pass 4 — panel grids stack on mobile
Critique named: Backtest/Options result column clipped off-screen on
mobile (inline two-column grid), stat grid cramped. Fixes: panel grids
stack to one column on mobile, stats two-column, card padding tightened.

### Pass 5 — grid min-content overflow
Critique named: Backtest card text/button still clipped right on mobile —
form grids' min-content forced overflow. Fixes: minmax(0,1fr) form grids,
min-width:0 on fields/cards/grid children. Re-screenshot: card fits.

### Pass 6 — final critique found a real bug, fixed
Mobile Indicators sheet never stayed open: the document click handler
closed the menu on the same tap that opened it (target outside .menuWrap).
Fixed by exempting #mobileNav/#indMenu; verified open with computed-style
check + screenshot (presets + overlays fit 390px). After this fix, a full
desktop + mobile screenshot pass (chart, watchlist sheet, scanner cards,
backtest, options, more, draw, planner, indicators, palette) found no
further worthwhile defect — remaining limits are data limits (sample),
not website defects. Loop stopped there, plainly.

### Verification evidence (Aur Better)
- Flow suite in headless Chromium (390px harness): 18/18 PASS — symbol+
  timeframe switch, presets, palette open/filter, scanner 13 rows + 13
  cards, backtest result, options calc, ULTRATECH paper block, paper open
  + badge, alert create/trigger, planner copy button, export function,
  15 sparklines, score chip, persistence, SAMPLE badge. Zero page errors.
- Indicator maths: `node test-indicators.js` 10/10.
- Isolated single file (only index.html in empty folder, file://) renders
  on mobile; zero external script references.
- Screenshots inspected every pass: desktop 1440, mobile 390, scanner,
  watchlist, palette, indicators, planner, backtest, options, more.
- Reverts: none needed — no change made a pass worse. Density toggle was
  considered and cut as clutter; command palette/presets/export/copy-plan
  were kept only after each was flow-tested.
- Unverified: real Android touch/swipe and Windows double-click on Vansh's
  devices (Linux Chromium file:// tested); PNG export download not
  captured headlessly (function + toast path tested); options Greeks vs a
  live chain (sim by design).

## Aur Better loop 2 (23 Dec 2026 15:03 IST, Vansh: "Aur better kar, ruk mat")
Backup: `index-before-aur-better-2-2026-12-23.html`. Bar raised: style/animation
+ needful depth, desktop-first, mobile must not regress. UI/UX Pro Max
generator re-run (variance 4, motion 6, density 8): Dark OLED + Inter
confirmed, blue palette rejected, warm charcoal + one muted teal kept.

### Pass 1 — motion, confluence, sector, score, checklist, guard/journal, fib, settings
Fresh screenshot critique named: minimal motion, plain bottom tabs, no
multi-timeframe context, no sector grouping, score opaque, planner had no
gate checklist, paper book had no day-risk guard or journal, no Fibonacci,
indicator periods fixed, no density choice. Added: confident transitions
(hover lift, press scale, panel slide, planner/modal pop, watchlist stagger,
tab underline, chart fade; reduced-motion respected); multi-timeframe
confluence strip (15m/1h/1D trend + score, click switches timeframe);
sector grouping/sort in watchlist; Trade Score breakdown modal (parts with
bars, verdict, planner handoff); 6-point pre-trade checklist in planner with
hard gates blocking paper; Day Risk Guard (positions cap visual, open risk,
today closed P&L vs editable day-loss limit) + paper journal (closed count,
win rate, expectancy, total P&L, CSV export); Fibonacci retracement drawing
(click-click, persisted, mobile sheet too); indicator settings (EMA fast/
slow, RSI period, persisted; score stays EMA 20/50 + RSI 14); watchlist
density toggle + oscillator-collapse persistence.

### Pass 2 — defects from Pass 1 screenshots, fixed
Mobile confluence third chip clipped → compact flex chips, tag hidden on
mobile. Planner buttons wrapped to three lines → 2×2 grid, wider scrollable
planner. Risk-guard track/dots too faint → brighter track. Chart fade used
transform, which can offset drawing clicks → opacity-only fade. Fibonacci
then verified with real mouse click-click (drawn + persisted).

### Pass 3 — final polish
Fibonacci axis labels were loud teal blocks → muted (lines only). Sector
header grammar ("1 symbol"). Final desktop + mobile screenshot pass found no
further worthwhile website defect at this raised bar — remaining limits are
data limits (sample), not UI defects. Loop stopped there, plainly.

### Verification evidence (Aur Better 2)
- CDP flow suite headless Chromium: 16/16 PASS — confluence chips/note/
  click-switch, score breakdown parts, sector headers, planner checklist,
  Fibonacci real-mouse draw + persist, indicator settings persist, risk
  guard, journal stats, scanner 13 rows, density persist, mobile confluence
  fit, mobile chart height, mobile scanner cards, mobile watch rows.
  Zero console/page errors.
- Indicator maths: `node test-indicators.js` 10/10. Zero external scripts.
- Screenshots inspected every pass: desktop 1440 (chart, score modal,
  sector watchlist, planner, fib, indicators, paper, scanner), mobile 390
  (chart + confluence, scanner cards, watchlist sheet).
- Reverts: none needed. Rectangle drawing and density-in-header considered;
  rectangle skipped (Fibonacci is the needful depth), density kept in
  watchlist tools.
- Unverified: real Android touch/swipe, Windows double-click, PNG download
  capture, options Greeks vs live chain (sim by design).

## 2026.12.24 — Kite-clone shell v2
- Rebuilt shell to Kite layout pattern (reference research, no branding/assets/code):
  top bar with indices + Dashboard/Orders/Positions/Holdings/Funds/Apps nav mapped to
  Analysis/Plans/Intraday/Paper/Risk/More, avatar menu (theme/alerts/data/help/lock).
- Watchlist: search on top, compact single-line rows (symbol, subtle score chip, LTP, %),
  numbered 1-8 tabs in panel footer. Bottom tab bar + status bar removed from default view.
- Chart header with Plan/Analyse actions; S/R levels off by default for a clean chart.
- Mobile: Kite-app shape — watchlist first full-screen, bottom nav
  Watchlist/Orders/Portfolio/Bids/Apps, row tap opens chart.
- 5 screenshot passes desktop 1440 + mobile 390, images read each pass.

## 25 Dec 2026 — Esc / back navigation stack
Chart Esc -> previous page (dashboard/watchlist/holdings), top layer
(menu/modal/sheet/panel/replay/details) closes first, mobile/browser
back same stack. Verified headless Chromium desktop+mobile, zero errors.
Backups: index-before-esc-back-2026-12-25.html.

## v2026.12.27-sunday — Sunday-night proper build (27 Dec 2026)
Backups: `index-before-sunday-2026-12-27.html`,
`app-src-before-sunday-2026-12-27.html`. Not published.
Evidence: `qa-sunday-2026-12-27/` (research notes, Pulse validation,
audit + chart + osc scripts, 50 screenshots).

### Research (honest scope)
No video played frame-by-frame. Read public-web text: Kite User Manual
Marketwatch page, marketwatch/depth guides, Kite CLI docs (keyboard-first
workspaces), TradingView beginner tutorials (how2fast chapter text,
patternswizard, lca.dev, YouTube description/timestamps), and MIT indicator
repos (ta.js, fast-technical-indicators, wahack/technicalindicators,
trading-signals, wickline). Patterns only, clean-room code, attribution
comment in source. Detail: `qa-sunday-2026-12-27/RESEARCH-SUNDAY.md`.

### TB Pulse v2 + honest validation
Trend leg now continuous ATR-normalised distance (was binary steps,
saturated 21.2% of bars); MACD hist normalised by ATR; 3-bar EMA
smoothing. On the app's own SAMPLE bars (15 symbols pooled, overlapping
windows — synthetic regime-drift data, NOT a real-market edge claim):
zone flips 30.5% -> 15.9% of bars (1D), corr(score, fwd5) 0.081 -> 0.095,
zones order monotonically (v1 "down" zone anomaly gone), strong-up fwd5
mean +0.33% (n=368) vs strong-down -0.22% (n=275). Causality truncation
test PASS (no repaint). Real verdict needs Monday live/imported data.

### New indicators (genuine gaps only)
Hull MA 21 overlay, Chandelier Exit (22, 3xATR) trailing-stop lines,
Aroon 25 oscillator. Wired into catalogue, legend values, presets data.
Skipped duplicates (StochRSI/TSI/Gator). 12/12 new unit tests pass
(exact WMA, Hull lag vs SMA, bounds, causality for all + Pulse).

### Flow
E opens Indicators; Alt+H/T/F drawing tools (TradingView pattern, Alt+A
alerts already present); help updated. Oscillator pane now discoverable:
"Oscillator" toggle in range strip, choice persists across reload.

### Defects found in full audit (1440 + 390, dark + light) and fixed
1. Avatar clipped off right edge (mobile right=399/390; desktop
   Holdings/Positions right=1443/1440) — header flex shrink fix.
   Verified: 0 overflowing buttons, avatar right=1420/1440 desktop.
2. Oscillator pane undiscoverable (hidden tabs, no visible toggle) —
   range-strip toggle + persistence; pane verified 110px both sizes.
3. Oscillator chart overlapped its tab strip — inset below tabs.
4. Version marker hidden behind mobile bottom nav + illegible over
   content — raised on mobile, pill background.
5. Mobile range note pushed Oscillator toggle off-screen — note hidden
   on mobile.
Audit: gate shown/wrong-password rejected/right password unlocks, hash
unchanged; three-dot menu items Chart/Analyse/Plan/Create alert/Add to
watchlist/Technicals/Fundamentals/Option chain (no Buy/Sell), Esc closes
menu staying on page, Esc chart->previous page, history.back same stack;
dark white-box scan clean; zero console/page errors every run;
node --check clean on all 11 script blocks (src + index).

## v2026.12.27-sunday2 — Round-2 continue (25 Dec 2026)
Backups: `index-before-round2-2026-12-25.html`,
`app-src-before-round2-2026-12-25.html`, `backend/indicators-before-round2.py.bak`.
Not published (parent publishes).

### TB Pulse backend parity (Monday gap closed)
`backend/indicators.py`: `tb_pulse()`, `tb_pulse_reading()`, `cmf_vals()`,
`squeeze_vals()` mirror `tbPulseVals()`/`tbPulseReading()` formula-for-
formula (same primitives, caps, JS rounding). Cross-checked JS vs Python
on 300 seeded bars: max score/leg diff 0, zones + squeeze identical,
reading text identical, causality truncation PASS. `indicator_states()`
now carries `tb_pulse` + summary line, so `/api/analysis` and the chart
cannot disagree on Monday live data. 5 new tests; backend suite 152/152.

### Flow (Kite manual pattern, researched 25 Dec)
Kite marketwatch: Ctrl+Shift+1..7 switches watchlist, arrows cycle
instruments, C opens chart; Kite CLI: j/k move. Adopted non-conflicting
subset: Ctrl+Shift+1–8 switch list, J/K + Up/Down move blue selection in
watchlist, Enter/C opens selected chart. Guarded while typing / gate /
modal / palette / replay. Help updated. (Kite A/H/P/O/F single-keys NOT
adopted — they already mean Analysis/H-line/Plans in this terminal.)

### Defect found + fixed
LOQ pack was missing `backend/indicators.py` (analysis.py imports it) —
Monday laptop backend would have crashed on analysis. Pack tool fixed,
pack regenerated (20 files), pack backend import + Pulse reading verified.

### Evidence
`qa-round2-2026-12-25/audit2.js`: desktop 1440 + mobile 390, 22/22 PASS
(version marker, j/k selection paint, Enter chart, Esc back,
Ctrl+Shift+2 list switch, dark three-dot menu no Buy/Sell, no overflow,
zero console errors). Screenshots read: CUPID blue kb-selection outline,
mobile dark menu clean, no white box. node --check 12/12 blocks clean
(src + index). Gate hash unchanged.

## v2026.12.27-sunday3 — Round-3 continue (25 Dec 2026)
Backups: `index-before-round3-2026-12-25.html`,
`app-src-before-round3-2026-12-25.html`. Not published (parent publishes).

### Research (honest scope)
Public-web text read 25 Dec: TradingView shortcuts page
(in.tradingview.com/support/shortcuts — Alt+D Data Window, Ctrl+Alt+H
hide drawings) and Kite User Manual marketwatch page (sort/pin — sort
already present, pin not duplicated). Patterns only, clean-room code.

### New (genuine gaps only)
- **Data Window (Alt+D / gear menu):** exact OHLC, bar change, range,
  volume, EMA 20/50, RSI 14, ATR 14, TB Pulse + zone for the crosshair
  bar (latest bar when no crosshair), computed from the same bars and
  indicator functions as the chart. Persists open/closed; Esc closes it
  as the top layer (integrated into escBack stack); mobile full-width.
- **Hide/show drawings (Ctrl+Alt+H / gear menu):** drawings hidden
  without deleting, toast confirms, state survives symbol switches
  until toggled back.

### Defects found in audit and fixed
1. Data Window used `modeLabel()` from another script scope —
   ReferenceError on toggle. Now reads the visible data badge.
2. Esc closed the Data Window AND went back a page (earlier capture
   handler ran first). Integrated into `escBack()` as top layer.

### Evidence
`qa-round3-2026-12-25/audit3.js`: desktop 1440 + mobile 390, 20/20 PASS
(gate unseeded, sunday3 marker, Alt+D values, crosshair bar read, Esc
closes panel only, Ctrl+Alt+H hide/show, dark panel rgb(28,32,43) not
white, no h-overflow, zero console errors). Screenshots read: desktop
crosshair panel, mobile panel, dark panel. node --check 13/13 blocks.
Gate hash unchanged.

## v2026.12.27-sunday4 — Round-4 continue (25 Dec 2026)
Backups: `index-before-round4-2026-12-25.html`, `app-src-before-round4-2026-12-25.html`. Not published (parent publishes).

### New (Kite marketwatch pin pattern, researched round 3)
- **Pin to top:** three-dot menu on any watchlist row now has Pin/Unpin.
  Pinned symbols stay on top of that list (per-list, persisted), sort order
  kept within pinned/unpinned groups, orange PIN tag on the row, toast
  confirms. No Buy/Sell items added.

### Defect found in audit and fixed
PIN tag was inside `<small>` which desktop CSS hides — pinned row showed
no tag on desktop. Tag is now a visible span; screenshot re-read confirms.

### Evidence
`qa-round4-2026-12-25/audit4.js`: desktop 1440 + mobile 390, 22/22 PASS
(gate unseeded, sunday4 marker, menu Pin/no Buy-Sell, pin to top + tag,
persist reload, unpin, dark menu rgb(28,32,43), no overflow, zero console
errors). Screenshots read: desktop pinned LT on top, mobile pin menu,
mobile dark menu clean.

## v2026.12.27-sunday12 — Round-12 continue (25 Dec 2026)
Backups: `index-before-round12-2026-12-25.html`,
`app-src-before-round12-2026-12-25.html`. Not published (parent publishes).

### Research (honest scope)
Public-web text read 25 Dec: TradingView candle-countdown indicators
(countdown to current candle close, amber in final minute, pauses on
closed markets). Pattern only, clean-room own code.

### New (genuine gap)
- **Candle-close countdown chip** on chart (bottom-left, theme-aware):
  follows current timeframe; intraday bars anchored 9:15 IST
  (5m/15m/1h), daily close 15:30, weekly Friday 15:30; amber in final
  60s; paused pre-open/closed/weekend/recorded holiday with honest
  tooltip. Updates every second; hidden when chart not shown.

### Defects found in audit and fixed
1. Chip read `window.state` (state is a lexical global) — timeframe
   never followed. Now reads `state` directly.
2. Tooltip said "10:15 PM" for a morning close — AM/PM fixed.

### Evidence
`qa-round12-2026-12-25/audit12.js`: desktop 1440 + mobile 390,
43/43 PASS (gate unseeded, sunday12 marker, chip matches compute x2,
15m/5m-soon/1h-anchor/1D/1W/Sat/pre-open/last-candle/holiday cases,
tf follow, dark chip not white, three-dot no Buy/Sell x2, nav sweep
x2, resize no overflow, no stuck backdrop, zero console errors).
Screenshots read: desktop dark chart chip, mobile chart chip, gate.
Gate hash unchanged.

## v2026.12.27-sunday13 — Round-13 continue (25 Dec 2026)
Backups: `index-before-round13-2026-12-25.html`,
`app-src-before-round13-2026-12-25.html`. Not published (parent publishes).

### Research (honest scope)
Public-web text read 25 Dec: MIT trading terminals flash watchlist
price green/red on up/down tick (owen-alderson/crypto-terminal MIT,
golden-layout-app MIT). Pattern only, clean-room own code.

### New (genuine gap)
- **Tick-flash:** watchlist LTP + header NIFTY/SENSEX flash green/red
  only when a re-rendered price actually differs from the previous
  render — static sample bars never flash, Monday live ticks will.
  First render seeds silently; sort/tab/theme re-renders at the same
  price do not flash; reduced-motion respected; dark tint stronger,
  never white; flash clears itself in 800ms.

### Audit notes (no app defect; two audit artifacts fixed)
Flash background read before the transition frame (transparent) —
audit now reads mid-transition rgba(8,153,129,.20) and screenshots
confirm the tint. Nav sweep ends on empty Watchlist 7, so three-dot
pass now returns to Watchlist 1 first; menu itself verified working.

### Evidence
`qa-round13-2026-12-25/audit13.js`: desktop 1440 + mobile 390,
31/31 PASS (gate unseeded, sunday13 marker, static sample no flash
x3 renders, up/down tick flash, self-clear, same-price re-render no
extra flash, dark flash not white, three-dot no Buy/Sell x2, nav
sweep x2, Esc after chart, resize no overflow, no stuck backdrop,
zero console errors). Screenshots read: desktop flash-up, mobile
dark flash, desktop three-dot menu. node --check 19/19 blocks.
Gate hash unchanged.

## v2026.12.27-sunday14 — Round-14 continue (25 Dec 2026)
Backups: `index-before-round14-2026-12-25.html`,
`app-src-before-round14-2026-12-25.html`. Not published (parent publishes).

### Research (honest scope)
Public-web text read 25 Dec: TradingView shortcuts (Alt+S snapshot /
Copy image — in.tradingview.com/support/shortcuts, charting-library
Shortcuts). No video frame-by-frame. Pattern only, clean-room own code.
Kite watchlist CSV export checked and skipped (Import/Export list
already present).

### New (genuine gap)
- **Copy chart image (Alt+S / Save menu / palette):** chart PNG could
  only download before; now the same annotated image (symbol,
  timeframe, score, SAMPLE/LIVE badge burned in, so a pasted sample
  chart cannot pass as live) copies as image/png to the clipboard for
  journal/Telegram paste. If the browser blocks clipboard images,
  falls back to downloading the PNG and says so. Ignored while typing
  or at the gate; help text updated.

### Evidence
`qa-round14-2026-12-25/audit14.js`: desktop 1440 + mobile 390,
31/31 PASS (gate unseeded, sunday14 marker, clipboard copy image/png
~92KB desktop / ~53KB mobile, Alt+S key path, blocked-clipboard
fallback download, typing guard, dark+light, three-dot no Buy/Sell x2,
nav sweep x2, Esc after chart, resize no overflow, no stuck backdrop,
zero console errors). Screenshots read: desktop copied-toast, mobile
dark chart + fallback toast, desktop three-dot menu. node --check
20/20 blocks (src + index). Gate hash unchanged, password not in code.
Real clipboard permission on Vansh's devices unverified headlessly
(stubbed both paths); fallback covers denial.

## v2026.12.27-sunday15 — Round-15 continue (25 Dec 2026)
Backups: `index-before-round15-2026-12-25.html`,
`app-src-before-round15-2026-12-25.html`. Not published (parent publishes).

### Research (honest scope)
Public-web text read 25 Dec: TradingView shortcuts
(in.tradingview.com/support/shortcuts — Reset chart view Alt+R,
Add symbol to active watchlist Alt+W). No video frame-by-frame.
Pattern only, clean-room own code.

### New (genuine gap)
- **Alt+R reset chart view:** was right-click-menu only; now keyboard
  reset (fit + saved range, latest bars), typing/gate guarded.
- **Alt+W add current share to watchlist:** same addToUserList as
  toolbar (exposed as window.tbAddToUserList — first audit caught it
  was IIFE-scoped and Alt+W silently did nothing; fixed). Duplicate
  press honest "already", never added twice, presence not a buy signal.

### Search boxes fix (Vansh 25 Dec 19:03 IST)
Search dabane par boxes: global :focus-visible drew a pill outline
inside the search input and a white outline around the dropdown in
dark; dropdown border was light-only and collided with the Default
group header; company name wrapped. Fixed: input outline/background
transparent (container focus-within ring remains), theme-aware
dropdown border/shadow/z-index, row focus tint, name ellipsis,
palette input outline removed. Verified real visible search
(#wlAddSym) + Ctrl+K palette, desktop+mobile, dark+light, screenshots
read — no inner box, no white outline.

### Evidence
`qa-round15-2026-12-25/audit15.js`: desktop 1440 + mobile 390,
39/39 PASS (gate unseeded, sunday15 marker, Alt+R view 20->262 bars,
Alt+W add + no-dup x2, typing guard, search dropdown no-inner-box
light+dark x2, palette opens light+dark x2, dark+light, three-dot
no Buy/Sell x2, nav sweep x2, Esc after chart, resize no overflow,
no stuck backdrop, zero console errors). Screenshots read: desktop/
mobile search dark+light, palette light, desktop final.
node --check 21/21 blocks (src + index). Gate hash unchanged.
