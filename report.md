# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 6 of 30 · 97 traders watched · updated Dec 19 14:00

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 13 | 12 | 7-5 | 58% | 59¢ | $+39 | +3.0% |
| crowd_3 | 13 | 11 | 7-4 | 64% | 64¢ | $+113 | +9.4% |
| money_250k | 2 | 2 | 2-0 | 100% | 60¢ | $+159 | +79.5% |
| money_and_crowd | 3 | 3 | 3-0 | 100% | 80¢ | $+76 | +25.4% |
| unanimous_2 | 80 | 44 | 20-24 | 45% | 55¢ | $-244 | -3.8% |
| whale_100k | 14 | 13 | 10-3 | 77% | 57¢ | $+634 | +45.3% |
| conviction | 108 | 49 | 18-31 | 37% | 59¢ | $-1,896 | -26.0% |
| follow:BreakTheBank | 9 | 4 | 2-2 | 50% | 52¢ | $+255 | +28.3% |
| fade_money | 13 | 12 | 4-8 | 33% | 41¢ | $-162 | -12.5% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 0-1 (-100%) | 4-3 (+20%) | 4-1 (-1%) | — |
| crowd_3 | — | 4-2 (+33%) | 3-2 (-24%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | — | 3-0 (+25%) | — |
| unanimous_2 | 3-5 (+7%) | 15-19 (-10%) | 9-1 (+15%) | — |
| whale_100k | — | 8-2 (+67%) | 3-1 (-8%) | — |
| conviction | 2-2 (+30%) | 10-28 (-40%) | 11-3 (+3%) | 3-0 (+5%) |
| follow:BreakTheBank | 0-1 (-100%) | 2-2 (+48%) | 1-0 (+20%) | — |
| fade_money | 1-4 (-18%) | 3-4 (-15%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| nigiri99 | 149 | 67 | 46-21 | $+1,623 | +13.2% |
| cigarettes | 35 | 12 | 9-3 | $+1,098 | +57.8% |
| keeptheblueflag | 72 | 44 | 26-18 | $+524 | +8.7% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| VirIntrepidus | 5 | 3 | 2-1 | $+384 | +76.8% |
| BreakTheBank | 9 | 4 | 2-2 | $+255 | +28.3% |
| Sassy-Bucket | 1 | 1 | 1-0 | $+120 | +119.8% |
| 0x492442EaB586F242B53bDa | 1 | 1 | 1-0 | $+102 | +102.0% |
| AnonymousUsername | 34 | 20 | 12-8 | $+32 | +1.1% |
| CoffeeDespiser | 2 | 1 | 1-0 | $+18 | +18.3% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| sinasinner | 2 | 2 | 1-1 | $-10 | -4.8% |
| surfandturf | 5 | 4 | 2-2 | $-29 | -7.3% |
| pleaseletmealone | 3 | 1 | 0-1 | $-100 | -100.0% |
| 0xBc43c8bfBC4d77c2FC9011 | 36 | 19 | 10-9 | $-310 | -10.0% |
| Robloxlegend2008 | 34 | 16 | 5-11 | $-384 | -11.3% |
| CUTJALENHURTS | 16 | 8 | 2-6 | $-548 | -60.9% |
| 0x2c33 | 82 | 36 | 14-22 | $-953 | -18.3% |
| Flaznorp | 403 | 110 | 49-61 | $-1,133 | -4.7% |

**Strategies**
- `money_100k`: Side has >= $100K more watched-trader money than the other side
- `crowd_3`: 3+ watched traders on a side, and more traders than the other side
- `money_250k`: Side has >= $250K more watched-trader money than the other side
- `money_and_crowd`: money_100k and crowd_3 at once
- `unanimous_2`: 2+ watched traders on a side and nobody on the other side
- `whale_100k`: Any single watched trader has >= $100K on the side
- `conviction`: A trader's bet is >= 3x their own median position (and >= $5K)
- `follow:BreakTheBank`: Copy every BreakTheBank pre-game bet
- `fade_money`: CONTROL: bet AGAINST the money_100k side

**Most recent paper bets** (excluding per-trader copies)

- conviction: Leeds United FC vs. Fulham FC: O/U 3.5 → Under @ 80¢ [Flaznorp] — open
- conviction: Spread: Manchester City FC (-2.5) → Manchester City FC @ 38¢ [Flaznorp] — open
- conviction: Spread: Leeds United FC (-3.5) → Fulham FC @ 97¢ [Flaznorp] — open
- conviction: Utah vs. Edmonton Oilers → Edmonton Oilers @ 52¢ [keeptheblueflag] — open
- conviction: Manchester City FC vs. Hull City AFC: O/U 3.5 → Over @ 44¢ [Flaznorp] — open
- conviction: Spread: US Sassuolo Calcio (-1.5) → Parma Calcio 1913 @ 70¢ [Flaznorp] — open
- unanimous_2: Carrarese Calcio vs. US Avellino 1912: O/U 2.5 → Over @ 50¢ — open
- conviction: Will AFC Bournemouth win on 2026-12-19? → Yes @ 68¢ [Flaznorp] — open
- conviction: Liverpool FC vs. Tottenham Hotspur FC: O/U 0.5 → Over @ 96¢ [Flaznorp] — open
- conviction: Will Coventry City FC win on 2026-12-19? → No @ 88¢ [0x2c33] — open
- unanimous_2: Will Coventry City FC win on 2026-12-19? → No @ 88¢ — open
- unanimous_2: Liverpool FC vs. Tottenham Hotspur FC: O/U 2.5 → Over @ 64¢ — open
- conviction: Will Hull City AFC win on 2026-12-19? → No @ 92¢ [Flaznorp] — open
- unanimous_2: Leeds United FC vs. Fulham FC: O/U 2.5 → Under @ 56¢ — open
- conviction: Spread: Newcastle United FC (-2.5) → Brentford FC @ 97¢ [Flaznorp] — open
- conviction: Spread: Texas (-17.5) → Boise State @ 52¢ [keeptheblueflag] — open
- conviction: CE Sabadell FC vs. UD Las Palmas: O/U 2.5 → Under @ 55¢ [keeptheblueflag] — open
- conviction: US Sassuolo Calcio vs. Parma Calcio 1913: O/U 2.5 → Over @ 52¢ [keeptheblueflag] — open
- unanimous_2: US Sassuolo Calcio vs. Parma Calcio 1913: O/U 2.5 → Over @ 52¢ — open
- conviction: Spread: Manchester City FC (-1.5) → Hull City AFC @ 40¢ [Flaznorp] — open
- conviction: Will Real Racing Club win on 2026-12-19? → No @ 86¢ [Flaznorp] — open
- unanimous_2: Brentford FC vs. Newcastle United FC: O/U 2.5 → Under @ 40¢ — open
- conviction: Will Manchester City FC win on 2026-12-19? → Yes @ 80¢ [Flaznorp] — open
- conviction: Alcione Milano vs. Juventus Next Gen: O/U 2.5 → Over @ 52¢ [0x2c33] — open
- unanimous_2: Guanzate: Giorgio Tabacco vs Gabriel Debru → Giorgio Tabacco @ 38¢ — open

_Paper trading only. Small samples are noisy; treat early results with caution._