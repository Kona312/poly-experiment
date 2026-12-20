# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 7 of 30 · 98 traders watched · updated Dec 20 04:54

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 19 | 17 | 11-6 | 65% | 59¢ | $+289 | +16.0% |
| crowd_3 | 23 | 19 | 12-7 | 63% | 62¢ | $+96 | +4.8% |
| money_250k | 3 | 2 | 2-0 | 100% | 61¢ | $+159 | +79.5% |
| money_and_crowd | 6 | 5 | 4-1 | 80% | 73¢ | $-1 | -0.2% |
| unanimous_2 | 109 | 69 | 34-35 | 49% | 55¢ | $-126 | -1.3% |
| whale_100k | 28 | 21 | 15-6 | 71% | 54¢ | $+710 | +29.6% |
| conviction | 156 | 89 | 39-50 | 44% | 59¢ | $-2,193 | -15.7% |
| follow:BreakTheBank | 15 | 6 | 4-2 | 67% | 49¢ | $+623 | +44.5% |
| fade_money | 19 | 17 | 5-12 | 29% | 41¢ | $-443 | -24.6% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 1-1 (+37%) | 6-4 (+20%) | 5-1 (+3%) | — |
| crowd_3 | — | 7-5 (+13%) | 5-2 (-11%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | 0-1 (-100%) | 4-0 (+25%) | — |
| unanimous_2 | 5-7 (+16%) | 25-28 (-9%) | 14-1 (+18%) | 1-0 (+8%) |
| whale_100k | 0-1 (-100%) | 13-4 (+46%) | 4-1 (-2%) | — |
| conviction | 4-6 (+6%) | 26-42 (-23%) | 17-4 (+4%) | 11-2 (-10%) |
| follow:BreakTheBank | 0-2 (-100%) | 4-2 (+73%) | 1-0 (+20%) | — |
| fade_money | 1-6 (-42%) | 4-6 (-18%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| keeptheblueflag | 104 | 71 | 42-29 | $+907 | +9.5% |
| cigarettes | 42 | 23 | 14-9 | $+895 | +23.0% |
| nigiri99 | 203 | 104 | 62-42 | $+728 | +4.0% |
| BreakTheBank | 15 | 6 | 4-2 | $+623 | +44.5% |
| VirIntrepidus | 12 | 4 | 3-1 | $+534 | +66.8% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| Sassy-Bucket | 3 | 3 | 3-0 | $+318 | +106.0% |
| Mentallyillgambld | 6 | 1 | 1-0 | $+176 | +58.7% |
| AnonymousUsername | 43 | 27 | 17-10 | $+125 | +3.5% |
| chubbytoro | 4 | 2 | 2-0 | $+86 | +42.9% |
| CoffeeDespiser | 2 | 2 | 2-0 | $+46 | +22.9% |
| 0xBc43c8bfBC4d77c2FC9011 | 44 | 24 | 14-10 | $+23 | +0.6% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| sinasinner | 5 | 4 | 2-2 | $-19 | -4.8% |
| 0x492442EaB586F242B53bDa | 4 | 2 | 1-1 | $-98 | -32.7% |
| surfandturf | 8 | 6 | 3-3 | $-107 | -17.8% |
| fantasy7788 | 4 | 3 | 1-2 | $-137 | -45.8% |
| pleaseletmealone | 3 | 2 | 0-2 | $-200 | -100.0% |
| Robloxlegend2008 | 47 | 22 | 9-13 | $-247 | -5.6% |
| CUTJALENHURTS | 24 | 14 | 4-10 | $-955 | -56.2% |
| Flaznorp | 512 | 214 | 95-119 | $-1,387 | -3.0% |
| 0x2c33 | 100 | 72 | 33-39 | $-1,471 | -15.2% |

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

- unanimous_2: Ottawa Senators vs. Chicago Blackhawks → Ottawa Senators @ 70¢ — open
- conviction: Colts vs. Titans → Colts @ 50¢ [AnonymousUsername] — open
- crowd_3: Will Crystal Palace FC win on 2026-12-20? → No @ 68¢ — open
- unanimous_2: San Jose Sharks vs. Vancouver Canucks → Vancouver Canucks @ 40¢ — open
- conviction: Saints vs. Buccaneers → Buccaneers @ 72¢ [keeptheblueflag] — open
- whale_100k: Lakers vs. Nuggets → Lakers @ 32¢ [fantasy7788] — open
- conviction: Bears vs. Bills: O/U 54.5 → Under @ 48¢ [keeptheblueflag] — lost (-100)
- follow:BreakTheBank: Bears vs. Bills → Bills @ 64¢ [BreakTheBank] — open
- fade_money: Bears vs. Bills: O/U 54.5 → Under @ 48¢ — lost (-100)
- whale_100k: Bears vs. Bills: O/U 54.5 → Over @ 52¢ [sinasinner] — won (+90)
- money_100k: Bears vs. Bills: O/U 54.5 → Over @ 52¢ — won (+90)
- unanimous_2: Spread: Bills (-7.5) → Bills @ 32¢ — open
- conviction: Bulls vs. Mavericks → Mavericks @ 66¢ [Robloxlegend2008] — won (+50)
- crowd_3: Bears vs. Bills: O/U 52.5 → Under @ 40¢ — lost (-100)
- conviction: Texas Tech vs. Miami (FL) → Miami (FL) @ 74¢ [nigiri99] — open
- conviction: Spread: Bills (-2.5) → Bears @ 42¢ [nigiri99] — open
- conviction: Bears vs. Bills: O/U 52.5 → Under @ 40¢ [CUTJALENHURTS] — lost (-100)
- unanimous_2: Bears vs. Bills: O/U 52.5 → Under @ 40¢ — lost (-100)
- conviction: Tampa Bay Lightning vs. Toronto Maple Leafs → Tampa Bay Lightning @ 55¢ [Robloxlegend2008] — won (+83)
- conviction: Dallas Stars vs. Winnipeg Jets → Dallas Stars @ 60¢ [Robloxlegend2008] — lost (-100)
- conviction: Los Angeles Kings vs. Columbus Blue Jackets → Columbus Blue Jackets @ 46¢ [keeptheblueflag] — won (+120)
- fade_money: Los Angeles Kings vs. Columbus Blue Jackets → Columbus Blue Jackets @ 46¢ — won (+120)
- whale_100k: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ [0x492442EaB586F242B53bDa] — lost (-100)
- money_and_crowd: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — lost (-100)
- crowd_3: Los Angeles Kings vs. Columbus Blue Jackets → Los Angeles Kings @ 55¢ — lost (-100)

_Paper trading only. Small samples are noisy; treat early results with caution._