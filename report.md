# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 5 of 30 · 95 traders watched · updated Dec 18 22:22

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 5 | 4 | 3-1 | 75% | 67¢ | $+133 | +33.2% |
| crowd_3 | 6 | 5 | 2-3 | 40% | 71¢ | $-221 | -44.2% |
| money_250k | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| money_and_crowd | 2 | 1 | 1-0 | 100% | 81¢ | $+27 | +27.4% |
| unanimous_2 | 50 | 30 | 14-16 | 47% | 57¢ | $-149 | -3.7% |
| whale_100k | 6 | 5 | 4-1 | 80% | 59¢ | $+316 | +63.2% |
| conviction | 54 | 31 | 14-17 | 45% | 60¢ | $-760 | -20.0% |
| follow:BreakTheBank | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| fade_money | 5 | 4 | 1-3 | 25% | 33¢ | $+8 | +2.0% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | — | 2-0 (+103%) | 1-1 (-36%) | — |
| crowd_3 | — | 1-2 (-51%) | 1-1 (-35%) | — |
| money_250k | — | — | — | — |
| money_and_crowd | — | — | 1-0 (+27%) | — |
| unanimous_2 | 3-3 (+43%) | 9-13 (-20%) | 6-1 (+13%) | — |
| whale_100k | — | 4-0 (+104%) | 0-1 (-100%) | — |
| conviction | 1-0 (+160%) | 8-17 (-38%) | 6-1 (+14%) | 3-0 (+5%) |
| follow:BreakTheBank | — | — | — | — |
| fade_money | 1-1 (+104%) | 0-2 (-100%) | — | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| cigarettes | 25 | 9 | 8-1 | $+1,254 | +89.6% |
| keeptheblueflag | 40 | 28 | 18-10 | $+600 | +18.2% |
| nigiri99 | 100 | 41 | 27-14 | $+221 | +3.6% |
| totoro3miyazaki | 3 | 3 | 3-0 | $+175 | +58.4% |
| Sassy-Bucket | 1 | 1 | 1-0 | $+120 | +119.8% |
| AnonymousUsername | 32 | 18 | 11-7 | $+114 | +4.2% |
| Robloxlegend2008 | 4 | 3 | 1-2 | $+30 | +7.6% |
| CoffeeDespiser | 2 | 1 | 1-0 | $+18 | +18.3% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| sinasinner | 2 | 2 | 1-1 | $-10 | -4.8% |
| pleaseletmealone | 3 | 1 | 0-1 | $-100 | -100.0% |
| surfandturf | 3 | 2 | 0-2 | $-200 | -100.0% |
| 0x2c33 | 42 | 28 | 13-15 | $-227 | -6.5% |
| CUTJALENHURTS | 10 | 4 | 1-3 | $-254 | -63.5% |
| 0xBc43c8bfBC4d77c2FC9011 | 33 | 10 | 6-4 | $-389 | -20.5% |
| Flaznorp | 278 | 90 | 38-52 | $-1,671 | -8.2% |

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

- conviction: Predators vs. Rangers → Rangers @ 48¢ [nigiri99] — open
- unanimous_2: Predators vs. Rangers → Rangers @ 48¢ — open
- conviction: Jazz vs. Celtics → Celtics @ 82¢ [nigiri99] — open
- conviction: Islanders vs. Golden Knights → Islanders @ 38¢ [nigiri99] — open
- unanimous_2: Lakers vs. Timberwolves → Lakers @ 48¢ — open
- unanimous_2: Lakers vs. Timberwolves: O/U 225.5 → Over @ 48¢ — open
- conviction: Will US Lecce win on 2026-12-18? → No @ 92¢ [Flaznorp] — won (+8)
- fade_money: Will FC Bayern München win on 2026-12-18? → No @ 22¢ — lost (-100)
- money_and_crowd: Will FC Bayern München win on 2026-12-18? → Yes @ 78¢ — won (+27)
- money_100k: Will FC Bayern München win on 2026-12-18? → Yes @ 78¢ — won (+27)
- conviction: Exact Score: FC Bayern München 0 - 0 SV Werder Bremen? → No @ 99¢ [Flaznorp] — won (+1)
- unanimous_2: FC Bayern München vs. SV Werder Bremen: O/U 3.5 → Over @ 64¢ — lost (-100)
- conviction: Cincinnati vs. Alabama: O/U 54.5 → Over @ 56¢ [0x2c33] — open
- unanimous_2: Cincinnati vs. Alabama: O/U 54.5 → Over @ 56¢ — open
- fade_money: Cincinnati vs. Alabama → Cincinnati @ 16¢ — open
- conviction: Cincinnati vs. Alabama → Alabama @ 84¢ [0x2c33] — open
- whale_100k: Cincinnati vs. Alabama → Alabama @ 84¢ [0x2c33] — open
- money_and_crowd: Cincinnati vs. Alabama → Alabama @ 84¢ — open
- crowd_3: Cincinnati vs. Alabama → Alabama @ 84¢ — open
- money_100k: Cincinnati vs. Alabama → Alabama @ 84¢ — open
- unanimous_2: FC Bayern München vs. SV Werder Bremen: O/U 4.5 → Over @ 42¢ — lost (-100)
- crowd_3: Will FC Bayern München win on 2026-12-18? → Yes @ 76¢ — won (+31)
- conviction: Spread: FC Bayern München (-1.5) → FC Bayern München @ 57¢ [nigiri99] — won (+74)
- conviction: Seahawks vs. Eagles → Eagles @ 16¢ [0xBc43c8bfBC4d77c2FC9011] — open
- conviction: Knicks vs. Wizards: O/U 219.5 → Over @ 50¢ [keeptheblueflag] — open

_Paper trading only. Small samples are noisy; treat early results with caution._