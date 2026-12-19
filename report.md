# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 5 of 30 · 95 traders watched · updated Dec 19 00:27

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 11 | 4 | 3-1 | 75% | 58¢ | $+133 | +33.2% |
| crowd_3 | 9 | 5 | 2-3 | 40% | 65¢ | $-221 | -44.2% |
| money_250k | 1 | 0 | 0-0 | 0% | 44¢ | $+0 | +0.0% |
| money_and_crowd | 2 | 1 | 1-0 | 100% | 81¢ | $+27 | +27.4% |
| unanimous_2 | 62 | 30 | 14-16 | 47% | 55¢ | $-149 | -3.7% |
| whale_100k | 10 | 5 | 4-1 | 80% | 58¢ | $+316 | +63.2% |
| conviction | 67 | 31 | 14-17 | 45% | 58¢ | $-760 | -20.0% |
| follow:BreakTheBank | 6 | 0 | 0-0 | 0% | 54¢ | $+0 | +0.0% |
| fade_money | 11 | 4 | 1-3 | 25% | 42¢ | $+8 | +2.0% |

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
| cigarettes | 26 | 11 | 8-3 | $+1,094 | +64.4% |
| keeptheblueflag | 51 | 28 | 18-10 | $+600 | +18.2% |
| nigiri99 | 123 | 42 | 28-14 | $+301 | +4.9% |
| totoro3miyazaki | 9 | 3 | 3-0 | $+175 | +58.4% |
| Sassy-Bucket | 1 | 1 | 1-0 | $+120 | +119.8% |
| AnonymousUsername | 33 | 18 | 11-7 | $+114 | +4.2% |
| Robloxlegend2008 | 18 | 3 | 1-2 | $+30 | +7.6% |
| CoffeeDespiser | 2 | 1 | 1-0 | $+18 | +18.3% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| sinasinner | 2 | 2 | 1-1 | $-10 | -4.8% |
| pleaseletmealone | 3 | 1 | 0-1 | $-100 | -100.0% |
| surfandturf | 4 | 2 | 0-2 | $-200 | -100.0% |
| 0x2c33 | 49 | 28 | 13-15 | $-227 | -6.5% |
| CUTJALENHURTS | 12 | 4 | 1-3 | $-254 | -63.5% |
| 0xBc43c8bfBC4d77c2FC9011 | 34 | 11 | 6-5 | $-489 | -24.4% |
| Flaznorp | 300 | 91 | 39-52 | $-1,665 | -8.1% |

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

- unanimous_2: Cavaliers vs. Pistons: O/U 223.5 → Over @ 48¢ — open
- conviction: Magic vs. Nets: O/U 214.5 → Over @ 50¢ [0x2c33] — open
- unanimous_2: Magic vs. Nets: O/U 214.5 → Over @ 50¢ — open
- fade_money: Magic vs. Nets: O/U 213.5 → Under @ 48¢ — open
- conviction: Magic vs. Nets: O/U 213.5 → Over @ 52¢ [0x2c33] — open
- money_100k: Magic vs. Nets: O/U 213.5 → Over @ 52¢ — open
- crowd_3: Spread: Timberwolves (-1.5) → Lakers @ 50¢ — open
- conviction: Indiana vs. BYU: O/U 41.5 → Under @ 46¢ [keeptheblueflag] — open
- follow:BreakTheBank: Spread: Celtics (-12.5) → Celtics @ 52¢ [BreakTheBank] — open
- follow:BreakTheBank: Jazz vs. Celtics → Celtics @ 84¢ [BreakTheBank] — open
- fade_money: Jazz vs. Celtics → Jazz @ 16¢ — open
- whale_100k: Jazz vs. Celtics → Celtics @ 84¢ [BreakTheBank] — open
- unanimous_2: Jazz vs. Celtics → Celtics @ 84¢ — open
- money_100k: Jazz vs. Celtics → Celtics @ 84¢ — open
- unanimous_2: Spread: Timberwolves (-1.5) → Lakers @ 52¢ — open
- fade_money: Vancouver Whitecaps FC vs. New England Revolution: Team to Advance → Vancouver Whitecaps FC @ 76¢ — open
- money_100k: Vancouver Whitecaps FC vs. New England Revolution: Team to Advance → New England Revolution @ 24¢ — open
- crowd_3: Magic vs. Nets → Magic @ 56¢ — open
- unanimous_2: Spread: Celtics (-12.5) → Jazz @ 50¢ — open
- unanimous_2: Knicks vs. Wizards: O/U 221.5 → Over @ 50¢ — open
- fade_money: Indiana vs. BYU → Indiana @ 48¢ — open
- money_100k: Indiana vs. BYU → BYU @ 52¢ — open
- conviction: Vancouver Whitecaps FC vs. New England Revolution: Team to Advance → New England Revolution @ 24¢ [CUTJALENHURTS] — open
- unanimous_2: Vancouver Whitecaps FC vs. New England Revolution: Team to Advance → New England Revolution @ 24¢ — open
- conviction: Thunder vs. Hornets → Thunder @ 60¢ [keeptheblueflag] — open

_Paper trading only. Small samples are noisy; treat early results with caution._