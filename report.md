# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 5 of 30 · 95 traders watched · updated Dec 18 21:20

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 5 | 3 | 2-1 | 67% | 67¢ | $+106 | +35.2% |
| crowd_3 | 6 | 4 | 1-3 | 25% | 71¢ | $-252 | -63.0% |
| money_250k | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| money_and_crowd | 2 | 0 | 0-0 | 0% | 81¢ | $+0 | +0.0% |
| unanimous_2 | 49 | 25 | 11-14 | 44% | 57¢ | $-277 | -8.4% |
| whale_100k | 6 | 4 | 3-1 | 75% | 59¢ | $+196 | +49.0% |
| conviction | 52 | 26 | 10-16 | 38% | 59¢ | $-778 | -23.6% |
| follow:BreakTheBank | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| fade_money | 5 | 3 | 1-2 | 33% | 33¢ | $+108 | +36.1% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | — | 2-0 (+103%) | 0-1 (-100%) | — |
| crowd_3 | — | 1-2 (-51%) | 0-1 (-100%) | — |
| money_250k | — | — | — | — |
| money_and_crowd | — | — | — | — |
| unanimous_2 | 1-3 (-35%) | 9-11 (-9%) | 5-1 (+13%) | — |
| whale_100k | — | 3-0 (+99%) | 0-1 (-100%) | — |
| conviction | 1-0 (+160%) | 7-16 (-40%) | 5-1 (+11%) | 1-0 (+6%) |
| follow:BreakTheBank | — | — | — | — |
| fade_money | 1-0 (+308%) | 0-2 (-100%) | — | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| cigarettes | 25 | 8 | 7-1 | $+1,226 | +102.1% |
| keeptheblueflag | 39 | 26 | 17-9 | $+491 | +16.4% |
| nigiri99 | 97 | 38 | 25-13 | $+239 | +4.3% |
| AnonymousUsername | 32 | 17 | 11-6 | $+214 | +8.2% |
| totoro3miyazaki | 3 | 2 | 2-0 | $+141 | +70.4% |
| sinasinner | 2 | 1 | 1-0 | $+90 | +90.5% |
| Robloxlegend2008 | 4 | 3 | 1-2 | $+30 | +7.6% |
| CoffeeDespiser | 2 | 1 | 1-0 | $+18 | +18.3% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| pleaseletmealone | 3 | 1 | 0-1 | $-100 | -100.0% |
| surfandturf | 3 | 2 | 0-2 | $-200 | -100.0% |
| CUTJALENHURTS | 10 | 4 | 1-3 | $-254 | -63.5% |
| 0xBc43c8bfBC4d77c2FC9011 | 33 | 10 | 6-4 | $-389 | -20.5% |
| 0x2c33 | 42 | 23 | 10-13 | $-464 | -16.0% |
| Flaznorp | 277 | 80 | 33-47 | $-1,531 | -9.1% |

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

- conviction: Islanders vs. Golden Knights → Islanders @ 38¢ [nigiri99] — open
- unanimous_2: Lakers vs. Timberwolves → Lakers @ 48¢ — open
- unanimous_2: Lakers vs. Timberwolves: O/U 225.5 → Over @ 48¢ — open
- conviction: Will US Lecce win on 2026-12-18? → No @ 92¢ [Flaznorp] — open
- fade_money: Will FC Bayern München win on 2026-12-18? → No @ 22¢ — open
- money_and_crowd: Will FC Bayern München win on 2026-12-18? → Yes @ 78¢ — open
- money_100k: Will FC Bayern München win on 2026-12-18? → Yes @ 78¢ — open
- conviction: Exact Score: FC Bayern München 0 - 0 SV Werder Bremen? → No @ 99¢ [Flaznorp] — open
- unanimous_2: FC Bayern München vs. SV Werder Bremen: O/U 3.5 → Over @ 64¢ — open
- conviction: Cincinnati vs. Alabama: O/U 54.5 → Over @ 56¢ [0x2c33] — open
- unanimous_2: Cincinnati vs. Alabama: O/U 54.5 → Over @ 56¢ — open
- fade_money: Cincinnati vs. Alabama → Cincinnati @ 16¢ — open
- conviction: Cincinnati vs. Alabama → Alabama @ 84¢ [0x2c33] — open
- whale_100k: Cincinnati vs. Alabama → Alabama @ 84¢ [0x2c33] — open
- money_and_crowd: Cincinnati vs. Alabama → Alabama @ 84¢ — open
- crowd_3: Cincinnati vs. Alabama → Alabama @ 84¢ — open
- money_100k: Cincinnati vs. Alabama → Alabama @ 84¢ — open
- unanimous_2: FC Bayern München vs. SV Werder Bremen: O/U 4.5 → Over @ 42¢ — open
- crowd_3: Will FC Bayern München win on 2026-12-18? → Yes @ 76¢ — open
- conviction: Spread: FC Bayern München (-1.5) → FC Bayern München @ 57¢ [nigiri99] — open
- conviction: Seahawks vs. Eagles → Eagles @ 16¢ [0xBc43c8bfBC4d77c2FC9011] — open
- conviction: Knicks vs. Wizards: O/U 219.5 → Over @ 50¢ [keeptheblueflag] — open
- unanimous_2: Will FC Bayern München vs. SV Werder Bremen end in a draw? → No @ 86¢ — open
- unanimous_2: Will SV Werder Bremen win on 2026-12-18? → No @ 90¢ — open
- conviction: Spread: Alabama (-14.5) → Alabama @ 46¢ [nigiri99] — open

_Paper trading only. Small samples are noisy; treat early results with caution._