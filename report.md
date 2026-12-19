# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 6 of 30 · 97 traders watched · updated Dec 19 22:55

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 17 | 14 | 9-5 | 64% | 59¢ | $+236 | +15.7% |
| crowd_3 | 19 | 16 | 11-5 | 69% | 64¢ | $+225 | +13.2% |
| money_250k | 3 | 2 | 2-0 | 100% | 61¢ | $+159 | +79.5% |
| money_and_crowd | 5 | 4 | 4-0 | 100% | 77¢ | $+99 | +24.7% |
| unanimous_2 | 101 | 64 | 32-32 | 50% | 55¢ | $+183 | +2.0% |
| whale_100k | 22 | 16 | 13-3 | 81% | 56¢ | $+828 | +48.7% |
| conviction | 143 | 77 | 34-43 | 44% | 60¢ | $-1,681 | -14.2% |
| follow:BreakTheBank | 14 | 5 | 3-2 | 60% | 48¢ | $+342 | +34.2% |
| fade_money | 17 | 14 | 4-10 | 29% | 41¢ | $-362 | -24.2% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 1-1 (+37%) | 4-3 (+20%) | 5-1 (+3%) | — |
| crowd_3 | — | 6-3 (+30%) | 5-2 (-11%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | — | 4-0 (+25%) | — |
| unanimous_2 | 5-7 (+16%) | 23-25 (-5%) | 13-1 (+18%) | 1-0 (+8%) |
| whale_100k | — | 10-2 (+70%) | 4-1 (-2%) | — |
| conviction | 4-5 (+18%) | 22-35 (-24%) | 17-4 (+4%) | 10-2 (-10%) |
| follow:BreakTheBank | 0-1 (-100%) | 3-2 (+53%) | 1-0 (+20%) | — |
| fade_money | 1-5 (-32%) | 3-5 (-25%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| nigiri99 | 196 | 89 | 56-33 | $+1,235 | +8.1% |
| keeptheblueflag | 92 | 64 | 39-25 | $+1,104 | +13.1% |
| cigarettes | 39 | 19 | 12-7 | $+944 | +27.8% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| VirIntrepidus | 9 | 3 | 2-1 | $+384 | +76.8% |
| BreakTheBank | 14 | 5 | 3-2 | $+342 | +34.2% |
| Sassy-Bucket | 2 | 2 | 2-0 | $+247 | +123.5% |
| Mentallyillgambld | 3 | 1 | 1-0 | $+176 | +58.7% |
| 0xBc43c8bfBC4d77c2FC9011 | 44 | 23 | 14-9 | $+123 | +3.5% |
| 0x492442EaB586F242B53bDa | 1 | 1 | 1-0 | $+102 | +102.0% |
| CoffeeDespiser | 2 | 2 | 2-0 | $+46 | +22.9% |
| chubbytoro | 4 | 1 | 1-0 | $+42 | +41.8% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| surfandturf | 6 | 5 | 3-2 | $-7 | -1.3% |
| sinasinner | 4 | 2 | 1-1 | $-10 | -4.8% |
| AnonymousUsername | 35 | 23 | 13-10 | $-21 | -0.6% |
| pleaseletmealone | 3 | 2 | 0-2 | $-200 | -100.0% |
| fantasy7788 | 3 | 2 | 0-2 | $-200 | -100.0% |
| Robloxlegend2008 | 38 | 17 | 5-12 | $-484 | -13.8% |
| CUTJALENHURTS | 21 | 10 | 3-7 | $-602 | -54.7% |
| 0x2c33 | 90 | 66 | 32-34 | $-742 | -8.6% |
| Flaznorp | 492 | 209 | 93-116 | $-1,227 | -2.8% |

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

- conviction: Spread: Trail Blazers (-5.5) → Hornets @ 56¢ [CUTJALENHURTS] — open
- unanimous_2: Spread: Trail Blazers (-5.5) → Hornets @ 56¢ — open
- conviction: St. Louis Blues vs. Washington Capitals → Washington Capitals @ 62¢ [nigiri99] — open
- fade_money: Trail Blazers vs. Hornets → Hornets @ 38¢ — open
- whale_100k: Trail Blazers vs. Hornets → Trail Blazers @ 62¢ [fantasy7788] — open
- money_100k: Trail Blazers vs. Hornets → Trail Blazers @ 62¢ — open
- conviction: Spread: Miami (FL) (-7.5) → Texas Tech @ 48¢ [nigiri99] — open
- conviction: Spread: Bills (-3.5) → Bears @ 50¢ [nigiri99] — open
- conviction: Spread: Bills (-10.5) → Bills @ 26¢ [nigiri99] — open
- unanimous_2: Spread: Bills (-10.5) → Bills @ 26¢ — open
- conviction: Texas Tech vs. Miami (FL): O/U 62.5 → Over @ 48¢ [nigiri99] — open
- money_250k: Bears vs. Bills → Bills @ 62¢ — open
- conviction: Spread: Seahawks (-13.5) → Eagles @ 56¢ [0x2c33] — open
- conviction: Seahawks vs. Eagles: O/U 38.5 → Under @ 44¢ [keeptheblueflag] — open
- unanimous_2: Seahawks vs. Eagles: O/U 38.5 → Over @ 56¢ — open
- conviction: Seahawks vs. Eagles: O/U 40.5 → Over @ 48¢ [Robloxlegend2008] — open
- unanimous_2: Magic vs. Hawks: O/U 218.5 → Over @ 44¢ — open
- crowd_3: Lakers vs. Nuggets → Lakers @ 30¢ — open
- conviction: Will Saint-Pierre Milizac vs. Paris Saint-Germain FC end in a draw? → No @ 98¢ [cigarettes] — open
- conviction: Spread: Real Sociedad de Fútbol (-1.5) → FC Barcelona @ 98¢ [Flaznorp] — won (+2)
- crowd_3: Spread: FC Barcelona (-4.5) → Real Sociedad de Fútbol @ 82¢ — won (+21)
- follow:BreakTheBank: Spread: Seahawks (-8.5) → Eagles @ 42¢ [BreakTheBank] — open
- conviction: Spread: Seahawks (-8.5) → Eagles @ 42¢ [BreakTheBank] — open
- follow:BreakTheBank: Spread: Seahawks (-10.5) → Eagles @ 48¢ [BreakTheBank] — open
- follow:BreakTheBank: Spread: Seahawks (-9.5) → Eagles @ 44¢ [BreakTheBank] — open

_Paper trading only. Small samples are noisy; treat early results with caution._