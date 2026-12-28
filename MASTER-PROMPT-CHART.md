# MASTER PROMPT — TradeBrain Chart Interface (Kite/TradingView standard)

Written 28 Dec 2026 at Vansh's direction: "prompt bana phele ek, ab tu aise
nhi sahi karega, tu ek master prompt bana aur rounds chala fir fix kr sab,
proper research kr aur dekh kaise hote hai interface."

This file is the controlling brief for the chart screen and everything that
feeds it (list, search, live data, auto-update). Build to this, not to a
feature list. Every defect Vansh reports is a failure of this prompt; fix the
class, not the instance, and prove it with the acceptance test named here.

Research basis (public web, clean-room patterns only, no copied code):
Zerodha Kite support/docs + Varsity, TradingView charting-library docs and
support, Lightweight Charts docs, Kite Connect docs. Honest limits: live Kite
chart pixels are login-gated and were not measured; exact Kite label
intervals/colours/flash durations are therefore pattern-level, not pixel-level.
NSE tick bands below are secondary-source; the per-symbol `tick_size` from the
Kite instrument dump is the authority.

---

## 0. Why Vansh keeps catching defects — the brief in one page

1. **Axis truth.** On 28 Dec the 1m chart bottom axis showed 08:30–09:56 at
   12:40 IST, and the right price axis showed 1011 / 1010 with no decimals.
   A trader reads time and price off the axes first; if either lies, nothing
   else on the screen is trusted. Axes are P0, not cosmetics.
2. **Chart must look analysed, not empty.** Professional traders draw the
   analysis on the chart: ceiling/floor, trend, buy-near / exit-if-wrong /
   target, averages, volume. Default ON, thin lines, candles never covered,
   and never a fake plan (round 169).
3. **Live means visibly live.** Candle, price line, list numbers move with the
   tick, immediately, without the list popping/rebuilding (rounds 160/163/164).
4. **Every share reachable.** Search covers all 10,414 NSE shares by name or
   code whether or not they are in a list (round 161); analysis pool is
   chhanta hua from the full master weekly (round 168).
5. **Update reaches him by itself.** Morning: bat once + Zerodha login once.
   After that fixes arrive within 15 minutes with a clear banner; refresh
   never brings back a stale cached page (rounds 166/167). He never downloads
   repeated zips, never restarts the bat mid-day.
6. **No dhokha.** Sample/test prices never dressed as live; Ready only when
   gain-vs-risk after charges ≥ 1.8, otherwise Almost ready (amber) / Watch /
   No plan yet with reason; profit never guaranteed; no order is ever placed
   here — Vansh approves and places orders himself in Kite.

## 1. Time axis (bottom) — exchange time, session-anchored

Pattern (Kite/TradingView): bar-index spacing — nights/weekends/holidays are
suppressed, Friday 15:25 sits directly before Monday 09:15, equal candle
width, a date label marks the new day. Chart timezone is exchange time
(UTC+05:30 Kolkata), never device time. Intraday bars are labelled by
bar-open time and anchored to the 09:15 session open, not clock hours.

Rules:
- Store epoch seconds (UTC). Format axis/crosshair/legend ONLY as
  Asia/Kolkata. A laptop set to UTC or New York shows the identical axis.
- Lightweight Charts renders its time axis in UTC by default: a
  `tickMarkFormatter` (axis) and `localization.timeFormatter`
  (crosshair/legend) in IST are mandatory on every chart instance
  (main, oscillator if visible, split/second chart). No instance may ship
  without them.
- Buckets anchored 09:15 IST: 1m = 09:15…15:29 (375 bars), 5m = 09:15,
  09:20 … 15:25 (75), 15m = 09:15, 09:30 … 15:15 (25), 1h = 09:15, 10:15 …
  15:15 (last partial). Never 09:00/10:00 clock buckets. Backend bar builder
  and frontend forming-candle rollover use the same anchoring.
- Labels adapt to zoom: intraday `HH:MM` 24h; day boundary `28 Dec`; daily
  `28 Dec`, wider zoom month/year. Labels never overlap — thin by pixel
  spacing, day-boundary labels have priority.
- Crosshair/legend always full: `28 Dec 2026, 12:40 IST` + O/H/L/C.
- Daily = one candle per trading day, date only, no weekend placeholders.
  Market hours 09:15–15:30 IST; after close prices freeze as "Market closed ·
  last prices", analysis stays open; next session resumes by itself;
  verified holidays (e.g. 26 Jan 2027) show Holiday, never invented.

Acceptance: at 12:40 IST the 1m axis right edge reads ≈12:40, first label of
the day 09:15; 5m Fri→Mon shows `…15:20, 15:25 | 28 Dec 09:15, 09:20…` with
no overnight gap; OS timezone change alters nothing; 1h first bar 09:15.

## 2. Price axis (right) — decimals always, per-symbol tick

Pattern (TradingView/Lightweight Charts): price formatting comes from the
symbol's own tick metadata (`precision` + `minMove`), never a global integer
format. Kite shows decimals on the right axis for every share.

Rules:
- `precision: 2` always for NSE equities/indices, at every price level.
  ₹1,009.53 must never render as 1010. No `toFixed(0)` anywhere a price is
  shown. (Known defect class: precision dropped to 0 above ₹1,000.)
- `minMove` = the symbol's `tick_size` from the Kite instrument master when
  known (NSE tick is price-linked: 0.01 <₹250, 0.05 ₹250–1,000, 0.10
  >1,000–5,000, 0.50 >5,000–10,000, 1 >10,000–20,000, 5 above — secondary
  source; master `tick_size` wins). Fallback 0.05, never 1.
- The format applies to EVERY series that can own the right scale: candles,
  line, area, split/second chart — not only the candle series. Overlay lines
  (EMA/VWAP/plan) share the scale and must not reset its format.
- Same 2-decimal format everywhere: axis ticks, last-price label, crosshair
  price, OHLC legend, buy/exit/target labels, watchlist LTP, Plan numbers.
  Tabular numerals; Indian digit grouping for large prices (11,792.10).
- Axis step is a nice multiple (1/2/2.5/5 × 10ⁿ) ≥ tick size, spaced
  ≥ ~28px; labels snap to that grid (1,410.00 / 1,412.50), never raw floats.
- Last price: dotted line across the pane + filled axis label, green/red vs
  previous close, 2 decimals inside. Previous close: faint dashed line +
  muted label where shown. Labels never overlap — last-price label wins,
  the neighbouring tick is suppressed.

Acceptance: INDUSINDBK ≈₹1,009 shows axis labels like 1,005.00 / 1,010.00 and
last-price label 1,009.53 exactly matching list LTP to the paisa; a ₹180
share and a ₹11,792 share both show 2 decimals; zooming never produces
0-decimal or 3+-decimal labels; line/area/split charts identical.

## 3. Analysis display — professional, default on, no clutter

Standard stack is small. Defaults (all toggleable in Indicators):
- ON: volume (bottom ~12–18%, up/down coloured, own scale), EMA 20/50
  (labelled "Average 20 days" style plain names in legend), ceiling/floor
  (support/resistance from swing touches, % distance + touch count),
  auto trend lines from swing highs/lows, intraday yesterday-close +
  today high/low.
- Plan lines (Buy near / Exit if wrong / First target) appear on chart open
  ONLY when score+trend checks pass — nakli plan kabhi nahi. Manual planner
  lines always on top. Gain-vs-risk after charges stated; below 1.8 =
  Almost ready amber, "not ready yet".
- One quiet summary strip above the chart (trend · ceiling · floor · today
  range · our score · Ready/Almost/No plan with reason). Never a box over
  candles; legend compact in corner, chart never covered.
- Style grammar everywhere: solid = live/primary, thin solid = averages,
  dashed = reference levels (ceiling/floor/pivots), dashed coloured =
  exit/target, shaded band = zone. Labels once, at right edge/axis — never
  repeated across the pane.
- Clutter cap: ≤ ~7 horizontal reference lines by default; lines within
  ~0.15% merge into one labelled zone. Anything more is opt-in.
- Session VWAP (resets 09:15) and pivots P/R1/S1 are intraday tools: shown
  on intraday timeframes when enabled, auto-hidden on daily. (Adopt only
  where they earn space; VWAP *or* EMA pair as direction tool, not all.)

Acceptance: fresh chart = candles + volume + averages + ceiling/floor +
trend + (plan lines iff setup passes) + strip; nothing covers candles at
390px or 1440px; toggle off/on works; no label overlaps another.

## 4. Live fluctuation — tick to screen, immediately

- Tick updates the forming candle in place (`series.update`, same timestamp
  replaces, next bucket appends). Never full `setData` per tick, never
  view/zoom/crosshair reset. Open fixed at bucket's first tick, high/low
  only expand, close = LTP, volume accumulates; colour flips live.
- Roll exactly at the 09:15-anchored bucket boundary; new candle opens at
  first tick after boundary; no tick = no fake candle. Yesterday's last
  candle stays closed; first tick of a new day starts a new candle.
- No debounce starvation: throttle/coalesce paints (list ~50ms, chart
  ~80ms), leading-edge immediate; backend broadcasts tick first, drops
  oldest under queue pressure, never the newest (rounds 160/164).
- Price line + last-price label move with every painted tick. Autoscale
  only when price exits visible range, with margin — no per-tick jitter.
- Stale/closed is explicit: after 15:30 "Market closed · last prices";
  backend down / login needed / laptop off stated plainly with tap-to-login;
  never silently frozen looking live, never fake prices.

Acceptance: synthetic ticks 100→102→99 in one bucket = one candle
O100 H102 L99 C99, zoom undisturbed; 150ms tick stream moves chart close,
price line and list numbers with row nodes unchanged; measured tick→paint
in tens of ms, not seconds.

## 5. Watchlist — calm, in place

- Row DOM built once, keyed by symbol; tick paints only that row's
  price/change/%/arrow/colour in place. Never `innerHTML` rebuild, never
  entrance animation replay, never re-sort/scroll/hover/focus disturbance
  on tick (round 163). Full rebuild only when list/tab/sort changes.
- Flash is brief and light (colour only, ~0.13 alpha class), unchanged
  price = no flash; day-change colour vs prev close is persistent and
  separate from tick flash. Tabular numerals, 2 decimals, no digit jitter.
- Header NIFTY/SENSEX paint in place the same way. Three-dot menu on every
  row (Chart | Analyse | Plan | Create alert | Add to my list | …), no
  Buy/Sell order actions anywhere.

Acceptance: fast tick stream — row node identity, order, height, scroll and
hover unchanged; only numbers change; open menu/search stays open.

## 6. Search — saare share, naam ya code

- Backend `/api/search` over the full NSE master (10,414 shares), name +
  code, count shown ("Searching 10,414 NSE shares…"), failure reason shown
  with one retry — never silently fall back to tracked-only (round 161).
- Ranking: exact code > code prefix > name-word prefix > substring.
  Results show `CODE — Full Company Name` (BAJAJFINANCE = Bajaj Finance;
  code alone never the only label). Small/untracked company: search → add →
  chart → live price → Plan/Analyse/alert all work.
- Ctrl+K and the list search box behave identically. Keyboard ↑/↓/Enter/Esc.
  Previous results stay visible while typing (no flicker); "no match" is
  distinct from loading/failure.
- Wide chhantni weekly: full master quote/volume filtered (penny, illiquid,
  wide spread, >12% chase out, reasons counted), top 300 liquid join the
  scan pool (~464); deep scan every 3–4 days, ranked top 40, best 20,
  weak benched with reason, min-stay 3 days (rounds 165/168). Best list is
  not a buy list.

Acceptance: random small company by name and by code found, added, priced,
charted on desktop + phone; count 10,414 visible; gibberish = honest
no-match; duplicate add = honest message.

## 7. Auto-update — subah ek baari, fir khud

- Morning ritual only: bat once, Zerodha login once (token expires ~06:00
  IST daily). Laptop-local by Vansh's decision (28 Dec): Kite keys stay in
  his `backend/.env`, never chat/screenshot/cloud.
- Update check at start + every 15 minutes against the published manifest;
  allow-listed files only, size+SHA256 verified, atomic swap, backup kept,
  rollback on failure, `.env` and `backend/data/` never touched, no
  downgrade, network failure = old version keeps running.
- Backend change = laptop program restarts itself; screen shows a clear
  banner "New version v… is ready — refresh this page to use it"
  (Refresh now / Later) until refreshed. Version always visible:
  "TradeBrain · v2026.12.28-mondayNNN" bottom-right + big on gate.
- Refresh never resurrects a stale page: strict no-cache headers on every
  response + page-vs-backend version guard with one cache-bust reload,
  back/forward-cache reload (round 167).

Acceptance: publish → within 15 min banner on his screen → refresh → new
version bottom-right; bat never restarted mid-day; refresh ×5 always the
newest version.

## 8. Rounds protocol — how every fix round runs

1. Read this prompt + CHANGELOG head. State the defect class being fixed.
2. Backup touched files into `qa-roundNNN-2026-12-28/` (or qa-master…).
3. Edit `app-src.html` AND `index.html` identically (index = app-src +
   inlined library/gate wrapper as existing build does — verify, don't
   assume), backend files as needed, bump version in index/app-src +
   `backend/updater.py` BACKEND_VERSION together.
4. Prove with the acceptance tests above: headless Chromium desktop + phone
   (390px), screenshots READ (not just captured), overflow 0, console
   errors 0, fake-backend live ticks where live behaviour is claimed.
5. Backend tests all pass (add a test per defect class), node --check every
   script block separately, manifest regenerated LAST
   (`tools_make_update_manifest.py`), 16/16 size+SHA256 match, LOQ pack +
   zip refreshed byte-identical, no `.env`/token/db inside, secret scan.
6. CHANGELOG entry in Vansh's words + jad + fix + proof. Publish is the
   parent's job (GitHub Pages + manifest); workers never publish, never
   enter the gate password.
7. Honest remainder stated: what is proved by fake backend/mock vs what
   only his laptop/Kite can prove. Never claim Kite/TradingView equality,
   never claim live-verified from mock, never guarantee profit.

Standing constraints: plain English inside the app (Hinglish chat only),
no boxy dabba UI, no jargon, fresh user must understand it, charges-after
truth everywhere, Almost ready amber below 1.8, sample wording only when
truly sample, gate is a deterrent (source public), Pulse is context only
(no proven edge), validation sessions before real-money reliance.
