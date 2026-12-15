# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 1 of 30 · 53 traders watched · updated Dec 14 20:30

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 1 | 0 | 0-0 | 0% | 52¢ | $+0 | +0.0% |
| crowd_3 | 3 | 2 | 1-1 | 50% | 66¢ | $-52 | -25.9% |
| money_and_crowd | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| unanimous_2 | 13 | 5 | 2-3 | 40% | 60¢ | $-200 | -25.0% |
| whale_100k | 1 | 0 | 0-0 | 0% | 52¢ | $+0 | +0.0% |
| conviction | 14 | 6 | 2-4 | 33% | 63¢ | $-228 | -20.7% |
| follow:BreakTheBank | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| fade_money | 1 | 0 | 0-0 | 0% | 48¢ | $+0 | +0.0% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | — | — | — | — |
| crowd_3 | — | 1-0 (+48%) | 0-1 (-100%) | — |
| money_and_crowd | — | — | — | — |
| unanimous_2 | — | 2-2 (-33%) | 2-1 (-12%) | — |
| whale_100k | — | — | — | — |
| conviction | — | 2-4 (-29%) | 2-1 (-10%) | 1-0 (+6%) |
| follow:BreakTheBank | — | — | — | — |
| fade_money | — | — | — | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| AnonymousUsername | 19 | 6 | 5-1 | $+419 | +32.2% |
| keeptheblueflag | 13 | 5 | 3-2 | $+35 | +7.0% |
| 0x2c33 | 9 | 4 | 0-4 | $-452 | -75.3% |
| Flaznorp | 80 | 17 | 5-12 | $-895 | -15.4% |

**Strategies**
- `money_100k`: Side has >= $100K more watched-trader money than the other side
- `crowd_3`: 3+ watched traders on a side, and more traders than the other side
- `money_and_crowd`: Both of the above at once
- `unanimous_2`: 2+ watched traders on a side and nobody on the other side
- `whale_100k`: Any single watched trader has >= $100K on the side
- `conviction`: A trader's bet is >= 3x their own median position (and >= $5K)
- `follow:BreakTheBank`: Copy every BreakTheBank pre-game bet
- `fade_money`: CONTROL: bet AGAINST the money_100k side

**Most recent paper bets** (excluding per-trader copies)

- unanimous_2: Knicks vs. Rockets → Rockets @ 52¢ — open
- crowd_3: Knicks vs. Rockets → Rockets @ 52¢ — open
- unanimous_2: Pelicans vs. Lakers → Lakers @ 72¢ — open
- unanimous_2: Spread: Lakers (-6.5) → Lakers @ 55¢ — open
- unanimous_2: Spread: Rockets (-1.5) → Knicks @ 52¢ — open
- conviction: Spread: Tottenham Hotspur FC (-1.5) → Hull City AFC @ 72¢ [Flaznorp] — won (+40)
- conviction: Hull City AFC vs. Tottenham Hotspur FC: O/U 5.5 → Under @ 94¢ [Flaznorp] — won (+6)
- conviction: Will RC Celta de Vigo win on 2026-12-14? → No @ 62¢ [Flaznorp] — won (+63)
- crowd_3: Will RCD Espanyol de Barcelona win on 2026-12-14? → No @ 68¢ — won (+48)
- crowd_3: Will Hull City AFC win on 2026-12-14? → No @ 80¢ — lost (-100)
- conviction: Spread: Sport Lisboa e Benfica (-1.5) → SC Braga @ 54¢ [keeptheblueflag] — won (+87)
- unanimous_2: Spread: Tottenham Hotspur FC (-1.5) → Hull City AFC @ 74¢ — won (+36)
- conviction: Will RCD Espanyol de Barcelona win on 2026-12-14? → No @ 68¢ [Flaznorp] — won (+48)
- unanimous_2: Will RCD Espanyol de Barcelona win on 2026-12-14? → No @ 68¢ — won (+48)
- conviction: Wizards vs. Celtics → Celtics @ 72¢ [Flaznorp] — open
- conviction: Hull City AFC vs. Tottenham Hotspur FC: Both Teams to Score → Yes @ 52¢ [Flaznorp] — lost (-100)
- unanimous_2: Hull City AFC vs. Tottenham Hotspur FC: Both Teams to Score → Yes @ 52¢ — lost (-100)
- conviction: CD Eldense vs. FC Andorra: O/U 2.5 → Under @ 56¢ [keeptheblueflag] — lost (-100)
- unanimous_2: Oilers vs. Canadiens → Canadiens @ 50¢ — open
- conviction: Will Atalanta BC win on 2026-12-14? → No @ 46¢ [Flaznorp] — lost (-100)
- conviction: Will Genoa CFC win on 2026-12-14? → No @ 78¢ [Flaznorp] — won (+29)
- unanimous_2: Will Genoa CFC win on 2026-12-14? → No @ 78¢ — won (+29)
- fade_money: Spread: 76ers (-2.5) → 76ers @ 48¢ — open
- conviction: Spread: 76ers (-2.5) → Magic @ 52¢ [0x2c33] — open
- whale_100k: Spread: 76ers (-2.5) → Magic @ 52¢ [0x2c33] — open

_Paper trading only. Small samples are noisy; treat early results with caution._