# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 6 of 30 · 97 traders watched · updated Dec 19 21:05

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 16 | 13 | 8-5 | 62% | 59¢ | $+62 | +4.4% |
| crowd_3 | 19 | 14 | 10-4 | 71% | 64¢ | $+304 | +20.2% |
| money_250k | 2 | 2 | 2-0 | 100% | 60¢ | $+159 | +79.5% |
| money_and_crowd | 5 | 4 | 4-0 | 100% | 77¢ | $+99 | +24.7% |
| unanimous_2 | 99 | 62 | 30-32 | 48% | 55¢ | $-108 | -1.3% |
| whale_100k | 21 | 14 | 11-3 | 79% | 56¢ | $+657 | +43.8% |
| conviction | 135 | 72 | 30-42 | 42% | 60¢ | $-1,978 | -18.1% |
| follow:BreakTheBank | 14 | 5 | 3-2 | 60% | 48¢ | $+342 | +34.2% |
| fade_money | 16 | 13 | 4-9 | 31% | 41¢ | $-262 | -18.7% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 0-1 (-100%) | 4-3 (+20%) | 5-1 (+3%) | — |
| crowd_3 | — | 6-2 (+45%) | 4-2 (-16%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | — | 4-0 (+25%) | — |
| unanimous_2 | 4-7 (+2%) | 21-25 (-7%) | 12-1 (+17%) | 1-0 (+8%) |
| whale_100k | — | 8-2 (+67%) | 4-1 (-2%) | — |
| conviction | 3-5 (-2%) | 19-35 (-28%) | 16-4 (+3%) | 8-1 (-5%) |
| follow:BreakTheBank | 0-1 (-100%) | 3-2 (+53%) | 1-0 (+20%) | — |
| fade_money | 1-5 (-32%) | 3-4 (-15%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| nigiri99 | 191 | 81 | 53-28 | $+1,608 | +11.3% |
| keeptheblueflag | 90 | 61 | 38-23 | $+1,172 | +15.2% |
| cigarettes | 39 | 19 | 12-7 | $+944 | +27.8% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| VirIntrepidus | 9 | 3 | 2-1 | $+384 | +76.8% |
| BreakTheBank | 14 | 5 | 3-2 | $+342 | +34.2% |
| Sassy-Bucket | 2 | 1 | 1-0 | $+120 | +119.8% |
| 0x492442EaB586F242B53bDa | 1 | 1 | 1-0 | $+102 | +102.0% |
| AnonymousUsername | 35 | 22 | 13-9 | $+79 | +2.6% |
| CoffeeDespiser | 2 | 2 | 2-0 | $+46 | +22.9% |
| chubbytoro | 4 | 1 | 1-0 | $+42 | +41.8% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| surfandturf | 6 | 5 | 3-2 | $-7 | -1.3% |
| sinasinner | 3 | 2 | 1-1 | $-10 | -4.8% |
| fantasy7788 | 2 | 1 | 0-1 | $-100 | -100.0% |
| 0xBc43c8bfBC4d77c2FC9011 | 43 | 20 | 11-9 | $-150 | -4.7% |
| pleaseletmealone | 3 | 2 | 0-2 | $-200 | -100.0% |
| Robloxlegend2008 | 38 | 17 | 5-12 | $-484 | -13.8% |
| CUTJALENHURTS | 19 | 8 | 2-6 | $-548 | -60.9% |
| 0x2c33 | 89 | 62 | 28-34 | $-1,002 | -12.5% |
| Flaznorp | 489 | 197 | 87-110 | $-1,478 | -3.6% |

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

- unanimous_2: Seahawks vs. Eagles: O/U 38.5 → Over @ 56¢ — open
- conviction: Seahawks vs. Eagles: O/U 40.5 → Over @ 48¢ [Robloxlegend2008] — open
- unanimous_2: Magic vs. Hawks: O/U 218.5 → Over @ 44¢ — open
- crowd_3: Lakers vs. Nuggets → Lakers @ 30¢ — open
- conviction: Will Saint-Pierre Milizac vs. Paris Saint-Germain FC end in a draw? → No @ 98¢ [cigarettes] — open
- conviction: Spread: Real Sociedad de Fútbol (-1.5) → FC Barcelona @ 98¢ [Flaznorp] — open
- crowd_3: Spread: FC Barcelona (-4.5) → Real Sociedad de Fútbol @ 82¢ — open
- follow:BreakTheBank: Spread: Seahawks (-8.5) → Eagles @ 42¢ [BreakTheBank] — open
- conviction: Spread: Seahawks (-8.5) → Eagles @ 42¢ [BreakTheBank] — open
- follow:BreakTheBank: Spread: Seahawks (-10.5) → Eagles @ 48¢ [BreakTheBank] — open
- follow:BreakTheBank: Spread: Seahawks (-9.5) → Eagles @ 44¢ [BreakTheBank] — open
- whale_100k: Spread: Seahawks (-9.5) → Eagles @ 44¢ [BreakTheBank] — open
- conviction: Spread: Seahawks (-9.5) → Seahawks @ 56¢ [nigiri99] — open
- follow:BreakTheBank: Seahawks vs. Eagles → Eagles @ 16¢ [BreakTheBank] — open
- whale_100k: Seahawks vs. Eagles → Eagles @ 16¢ [BreakTheBank] — open
- conviction: Will FC Barcelona vs. Real Sociedad de Fútbol end in a draw? → No @ 92¢ [Flaznorp] — open
- conviction: Spread: Juventus FC (-2.5) → AS Roma @ 97¢ [Flaznorp] — open
- conviction: Will Crystal Palace FC win on 2026-12-20? → No @ 68¢ [CUTJALENHURTS] — open
- unanimous_2: Will Crystal Palace FC win on 2026-12-20? → No @ 68¢ — open
- conviction: Counter-Strike: B8 vs WBT (BO3) - DraculaN Playoffs → B8 @ 68¢ [0x2c33] — open
- whale_100k: Counter-Strike: B8 vs WBT (BO3) - DraculaN Playoffs → B8 @ 68¢ [0x2c33] — open
- conviction: Spread: Seahawks (-10.5) → Eagles @ 46¢ [VirIntrepidus] — open
- whale_100k: Spread: Seahawks (-10.5) → Seahawks @ 54¢ [sinasinner] — open
- unanimous_2: Spread: FC Barcelona (-4.5) → Real Sociedad de Fútbol @ 80¢ — open
- conviction: Spread: Packers (-13.5) → Packers @ 53¢ [0xBc43c8bfBC4d77c2FC9011] — open

_Paper trading only. Small samples are noisy; treat early results with caution._