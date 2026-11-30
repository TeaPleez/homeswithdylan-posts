# Monthly Victoria market update — method (set up Nov 29 2026)

Dylan's own branded carousel (his Canva design), refreshed each month with VREB's newest figures.
Slides: 1 cover, 2 ALL PROPERTY TYPES, 3 Detached, 4 Townhomes, 5 Condos. Templates in tpl/ (his exact
PNGs). mu_render.py only swaps the text that changes; everything else (photos, headshot, eXp logo,
labels, contact line) stays pixel-identical. Font: Inter (/usr/share/fonts/opentype/inter/).

## Where the numbers come from (verified against Dylan's Oct 2026 post — keep it identical)
Source: VREB's monthly "complete statistical package" PDF, linked from https://www.vreb.org/current-statistics
("View our complete statistical package here"). Also check the press release + summary PDF on the same page.
VREB also emails dylanccjones@gmail.com "<Month YYYY> Victoria Real Estate Board statistics package released
to media today" (from vrebmessages@vreb.org) — that email is the signal that a new month is out.

Read the PDF text with extract_pdf.js in the built-in browser pane (see the task prompt). Pages are numbered as in
the PDF (Oct 2026 layout, 29 pages):

| Field | Where | Oct 2026 value (check) |
|---|---|---|
| ALL: total sales + % | Comparative Activity "Grand Totals" (last page, "Page 8 of 8"): Units Sold This Year, % Change | 573, -7 % (press release says -7.1 %; use the release's one-decimal % when given) |
| ALL: sales volume + % | Grand Totals: Sales Dollars | $558,482,932 → show "$558.5M", -16 % |
| ALL: new listings + % | Grand Totals: Units Listed | 1,138, +1 % |
| ALL: active listings + % | Grand Totals: Active Listings at Month End | 3,594, +5 % |
| Detached sold + % | Press release p.1 "Sales by Property Type": Single family homes (all) | 303, -13.4 % → "13%" on slide |
| Townhome sold + % | same table: Townhomes | 90, +20 % |
| Condo sold + % | same table: Condominiums | 135, -15.1 % → "15%" |
| Benchmark + % (each type) | MLS® HPI tables, board-wide row "Victoria REB – SF-All" / "Victoria REB – Twn" / "Victoria REB – Con". First $ column = this month; 12-months-ago column = the 5th $ value. % = (this ÷ year-ago − 1), 1 decimal | SF $1,146,100 vs $1,147,900 = -0.2 %; Twn $766,900 vs $778,900 = -1.5 %; Con $535,600 vs $547,600 = -2.2 % |
| Detached new listings + % | Comparative Activity (Page 1 of 8): SUM of "Single Family - Residential" + "… Waterfront" + "… Acreage" Units Listed, this year vs last year | 370+32+44 = 446 vs 412+33+53 = 498 → -10 % |
| Detached days on market + % | Same three categories: Days To Sell weighted by Units Sold, this year vs last year | (44·245+104·11+73·27)/283 = 49 vs (47·290+117·14+54·25)/329 = 50.5 → -3 % |
| Townhome new listings / DOM | Comparative Activity (Page 2 of 8) "Row/Townhouse": Units Listed, Days To Sell, with the table's % Change | 195, +50 %; 44, +1 % |
| Condo new listings / DOM | Comparative Activity "Condo Apartment" | 312, -4 %; 58, +17 % |

Before using the method on a new month, re-run it on the PREVIOUS month's package if the layout looks different,
and confirm it reproduces known values. If a table moved or a row label changed, find it by its label, not page number.

Rounding on slides: counts as printed with thousands separators; prices as $1,146,100; % changes: whole numbers
for counts/DOM/listings (as Dylan did), one decimal for benchmark prices and for the release's headline sales %.
Zero change shows "0%" with no arrow.

## Caption format (Dylan's Nov 4 2026 post, plus his standing rules)
```
Victoria Real Estate Market Update | <Month YYYY> 🏡

<2–3 sentences: the headline (total sales and change, active listings) and VREB's own characterization of the
month (balanced / buyer's / seller's) if the release states one. Light, cheeky tone allowed; never round or
blur a figure for a joke.> Here's how each property type looked:
🏠 Detached
    •    <n> sold (<up/down> <x>% from last year)
    •    Benchmark price: $<price>
    •    <d> average days on market
🏘️ Townhomes
    •    …
🏢 Condos
    •    …
What it means:
<2–4 plain-language sentences for buyers and sellers, based only on the figures above. No predictions, no
"best time to buy", no hype.>
Every neighbourhood and property type moves a little differently. If you're thinking of buying or selling, I'd love
to walk you through what this means for your plans. 📩 DM me or send me a message anytime!

Source: Victoria Real Estate Board, <Month YYYY>. Prices are MLS® HPI benchmark prices for the Victoria Real Estate Board area.

Dylan Jones | eXp Realty

#VictoriaBC #YYJ #VictoriaRealEstate #VictoriaMarketUpdate #RealEstateMarket
```
Alt text: 1–2 sentences with "Victoria BC real estate market update <Month YYYY>" and the headline figures.

## Posting time
Next good slot after Dylan's OK: 12:00 pm or 6:00 pm Pacific, at least 45 min after now. Skip a slot if another
post is already scheduled within 2 hours of it in Business Suite (regular batch: Mon/Wed 6 pm, Fri 12 pm;
open houses Thu 6 pm). If the slot would be between 9:30 pm and 11:00 am, use 12:00 pm.
