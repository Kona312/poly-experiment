# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 6 of 30 · 98 traders watched · updated Dec 20 03:19

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 19 | 15 | 10-5 | 67% | 59¢ | $+298 | +18.6% |
| crowd_3 | 22 | 17 | 12-5 | 71% | 62¢ | $+296 | +16.4% |
| money_250k | 3 | 2 | 2-0 | 100% | 61¢ | $+159 | +79.5% |
| money_and_crowd | 6 | 4 | 4-0 | 100% | 73¢ | $+99 | +24.7% |
| unanimous_2 | 108 | 68 | 34-34 | 50% | 55¢ | $-26 | -0.3% |
| whale_100k | 28 | 19 | 14-5 | 74% | 54¢ | $+720 | +32.7% |
| conviction | 155 | 86 | 38-48 | 44% | 59¢ | $-1,963 | -14.6% |
| follow:BreakTheBank | 15 | 6 | 4-2 | 67% | 49¢ | $+623 | +44.5% |
| fade_money | 19 | 15 | 4-11 | 27% | 41¢ | $-462 | -28.9% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 1-1 (+37%) | 5-3 (+26%) | 5-1 (+3%) | — |
| crowd_3 | — | 7-3 (+34%) | 5-2 (-11%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | — | 4-0 (+25%) | — |
| unanimous_2 | 5-7 (+16%) | 25-27 (-8%) | 14-1 (+18%) | 1-0 (+8%) |
| whale_100k | 0-1 (-100%) | 12-3 (+52%) | 4-1 (-2%) | — |
| conviction | 4-6 (+6%) | 25-40 (-22%) | 17-4 (+4%) | 11-2 (-10%) |
| follow:BreakTheBank | 0-2 (-100%) | 4-2 (+73%) | 1-0 (+20%) | — |
| fade_money | 1-6 (-42%) | 3-5 (-25%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| keeptheblueflag | 101 | 68 | 41-27 | $+987 | +10.7% |
| nigiri99 | 202 | 101 | 61-40 | $+890 | +5.0% |
| cigarettes | 42 | 22 | 13-9 | $+748 | +19.7% |
| BreakTheBank | 15 | 6 | 4-2 | $+623 | +44.5% |
| VirIntrepidus | 12 | 4 | 3-1 | $+534 | +66.8% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| Sassy-Bucket | 3 | 3 | 3-0 | $+318 | +106.0% |
| Mentallyillgambld | 6 | 1 | 1-0 | $+176 | +58.7% |
| 0x492442EaB586F242B53bDa | 4 | 1 | 1-0 | $+102 | +102.0% |
| chubbytoro | 4 | 2 | 2-0 | $+86 | +42.9% |
| AnonymousUsername | 43 | 26 | 16-10 | $+79 | +2.3% |
| CoffeeDespiser | 2 | 2 | 2-0 | $+46 | +22.9% |
| 0xBc43c8bfBC4d77c2FC9011 | 44 | 24 | 14-10 | $+23 | +0.6% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| surfandturf | 8 | 6 | 3-3 | $-107 | -17.8% |
| sinasinner | 5 | 3 | 1-2 | $-110 | -36.5% |
| fantasy7788 | 4 | 3 | 1-2 | $-137 | -45.8% |
| pleaseletmealone | 3 | 2 | 0-2 | $-200 | -100.0% |
| Robloxlegend2008 | 47 | 21 | 8-13 | $-297 | -6.9% |
| CUTJALENHURTS | 24 | 13 | 4-9 | $-755 | -50.3% |
| 0x2c33 | 100 | 70 | 33-37 | $-1,171 | -12.5% |
| Flaznorp | 508 | 213 | 95-118 | $-1,187 | -2.6% |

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

- unanimous_2: San Jose Sharks vs. Vancouver Canucks → Vancouver Canucks @ 40¢ — open
- conviction: Saints vs. Buccaneers → Buccaneers @ 72¢ [keeptheblueflag] — open
- whale_100k: Lakers vs. Nuggets → Lakers @ 32¢ [fantasy7788] — open
- conviction: Bears vs. Bills: O/U 54.5 → Under @ 48¢ [keeptheblueflag] — open
- follow:BreakTheBank: Bears vs. Bills → Bills @ 64¢ [BreakTheBank] — open
- fade_money: Bears vs. Bills: O/U 54.5 → Under @ 48¢ — open
- whale_100k: Bears vs. Bills: O/U 54.5 → Over @ 52¢ [sinasinner] — open
- money_100k: Bears vs. Bills: O/U 54.5 → Over @ 52¢ — open
- unanimous_2: Spread: Bills (-7.5) → Bills @ 32¢ — open
- conviction: Bulls vs. Mavericks → Mavericks @ 66¢ [Robloxlegend2008] — open
- crowd_3: Bears vs. Bills: O/U 52.5 → Under @ 40¢ — open
- conviction: Texas Tech vs. Miami (FL) → Miami (FL) @ 74¢ [nigiri99] — open
- conviction: Spread: Bills (-2.5) → Bears @ 42¢ [nigiri99] — open
- conviction: Bears vs. Bills: O/U 52.5 → Under @ 40¢ [CUTJALENHURTS] — open
- unanimous_2: Bears vs. Bills: O/U 52.5 → Under @ 40¢ — open
- conviction: Tampa Bay Lightning vs. Toronto Maple Leafs → Tampa Bay Lightning @ 55¢ [Robloxlegend2008] — won (+83)
- conviction: Dallas Stars vs. Winnipeg Jets → Dallas Stars @ 60¢ [Robloxlegend2008] — lost (-100)
- conviction: Los Angeles Kings vs. Columbus Blue Jackets → Columbus Blue Jackets @ 46¢ [keeptheblueflag] — open
- fade_money: Los Angeles Kings vs. Columbus Blue Jackets → Columbus Blue Jackets @ 46¢ — open
- whale_100k: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ [0x492442EaB586F242B53bDa] — open
- money_and_crowd: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — open
- crowd_3: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — open
- money_100k: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — open
- conviction: Spread: Hawks (-4.5) → Magic @ 54¢ [keeptheblueflag] — lost (-100)
- unanimous_2: Spread: Hawks (-4.5) → Magic @ 54¢ — lost (-100)

_Paper trading only. Small samples are noisy; treat early results with caution._