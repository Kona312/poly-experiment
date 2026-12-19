# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 6 of 30 · 97 traders watched · updated Dec 19 23:57

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 18 | 14 | 9-5 | 64% | 59¢ | $+236 | +15.7% |
| crowd_3 | 21 | 16 | 11-5 | 69% | 63¢ | $+225 | +13.2% |
| money_250k | 3 | 2 | 2-0 | 100% | 61¢ | $+159 | +79.5% |
| money_and_crowd | 6 | 4 | 4-0 | 100% | 73¢ | $+99 | +24.7% |
| unanimous_2 | 105 | 64 | 32-32 | 50% | 55¢ | $+183 | +2.0% |
| whale_100k | 26 | 16 | 13-3 | 81% | 55¢ | $+828 | +48.7% |
| conviction | 149 | 79 | 36-43 | 46% | 59¢ | $-1,589 | -13.2% |
| follow:BreakTheBank | 14 | 5 | 3-2 | 60% | 48¢ | $+342 | +34.2% |
| fade_money | 18 | 14 | 4-10 | 29% | 41¢ | $-362 | -24.2% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 1-1 (+37%) | 4-3 (+20%) | 5-1 (+3%) | — |
| crowd_3 | — | 6-3 (+30%) | 5-2 (-11%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | — | 4-0 (+25%) | — |
| unanimous_2 | 5-7 (+16%) | 23-25 (-5%) | 13-1 (+18%) | 1-0 (+8%) |
| whale_100k | — | 10-2 (+70%) | 4-1 (-2%) | — |
| conviction | 4-5 (+18%) | 23-35 (-23%) | 17-4 (+4%) | 11-2 (-10%) |
| follow:BreakTheBank | 0-1 (-100%) | 3-2 (+53%) | 1-0 (+20%) | — |
| fade_money | 1-5 (-32%) | 3-5 (-25%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| keeptheblueflag | 96 | 65 | 40-25 | $+1,194 | +14.0% |
| nigiri99 | 196 | 92 | 57-35 | $+1,046 | +6.7% |
| cigarettes | 40 | 21 | 13-8 | $+848 | +22.9% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| VirIntrepidus | 10 | 3 | 2-1 | $+384 | +76.8% |
| BreakTheBank | 14 | 5 | 3-2 | $+342 | +34.2% |
| Sassy-Bucket | 3 | 2 | 2-0 | $+247 | +123.5% |
| Mentallyillgambld | 6 | 1 | 1-0 | $+176 | +58.7% |
| 0xBc43c8bfBC4d77c2FC9011 | 44 | 23 | 14-9 | $+123 | +3.5% |
| 0x492442EaB586F242B53bDa | 3 | 1 | 1-0 | $+102 | +102.0% |
| chubbytoro | 4 | 2 | 2-0 | $+86 | +42.9% |
| CoffeeDespiser | 2 | 2 | 2-0 | $+46 | +22.9% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| surfandturf | 6 | 5 | 3-2 | $-7 | -1.3% |
| sinasinner | 4 | 2 | 1-1 | $-10 | -4.8% |
| AnonymousUsername | 39 | 23 | 13-10 | $-21 | -0.6% |
| pleaseletmealone | 3 | 2 | 0-2 | $-200 | -100.0% |
| fantasy7788 | 3 | 2 | 0-2 | $-200 | -100.0% |
| Robloxlegend2008 | 43 | 17 | 5-12 | $-484 | -13.8% |
| CUTJALENHURTS | 23 | 10 | 3-7 | $-602 | -54.7% |
| 0x2c33 | 97 | 67 | 32-35 | $-842 | -9.7% |
| Flaznorp | 499 | 210 | 94-116 | $-1,019 | -2.3% |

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

- conviction: Tampa Bay Lightning vs. Toronto Maple Leafs → Tampa Bay Lightning @ 55¢ [Robloxlegend2008] — open
- conviction: Dallas Stars vs. Winnipeg Jets → Dallas Stars @ 60¢ [Robloxlegend2008] — open
- conviction: Los Angeles Kings vs. Columbus Blue Jackets → Columbus Blue Jackets @ 46¢ [keeptheblueflag] — open
- fade_money: Los Angeles Kings vs. Columbus Blue Jackets → Columbus Blue Jackets @ 46¢ — open
- whale_100k: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ [0x492442EaB586F242B53bDa] — open
- money_and_crowd: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — open
- crowd_3: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — open
- money_100k: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — open
- conviction: Spread: Hawks (-4.5) → Magic @ 54¢ [keeptheblueflag] — open
- unanimous_2: Spread: Hawks (-4.5) → Magic @ 54¢ — open
- crowd_3: Magic vs. Hawks → Hawks @ 58¢ — open
- conviction: Magic vs. Hawks → Magic @ 42¢ [Robloxlegend2008] — open
- whale_100k: Magic vs. Hawks → Magic @ 42¢ [Robloxlegend2008] — open
- unanimous_2: Will Manchester United FC win on 2026-12-20? → No @ 86¢ — open
- unanimous_2: Magic vs. Hawks: O/U 216.5 → Over @ 55¢ — open
- conviction: Bulls vs. Mavericks: O/U 227.5 → Under @ 50¢ [keeptheblueflag] — open
- whale_100k: Spread: Bills (-3.5) → Bears @ 50¢ [Mentallyillgambld] — open
- whale_100k: Spread: Miami (FL) (-7.5) → Miami (FL) @ 52¢ [Mentallyillgambld] — open
- unanimous_2: Will Club Atlético de Madrid win on 2026-12-20? → No @ 54¢ — open
- conviction: Spread: Trail Blazers (-5.5) → Hornets @ 56¢ [CUTJALENHURTS] — open
- unanimous_2: Spread: Trail Blazers (-5.5) → Hornets @ 56¢ — open
- conviction: St. Louis Blues vs. Washington Capitals → Washington Capitals @ 62¢ [nigiri99] — open
- fade_money: Trail Blazers vs. Hornets → Hornets @ 38¢ — open
- whale_100k: Trail Blazers vs. Hornets → Trail Blazers @ 62¢ [fantasy7788] — open
- money_100k: Trail Blazers vs. Hornets → Trail Blazers @ 62¢ — open

_Paper trading only. Small samples are noisy; treat early results with caution._