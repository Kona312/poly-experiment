# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 2 of 30 · 88 traders watched · updated Dec 15 21:29

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 1 | 1 | 1-0 | 100% | 52¢ | $+90 | +90.5% |
| crowd_3 | 3 | 3 | 1-2 | 33% | 66¢ | $-152 | -50.6% |
| money_and_crowd | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| unanimous_2 | 15 | 8 | 4-4 | 50% | 60¢ | $+10 | +0.8% |
| whale_100k | 1 | 1 | 1-0 | 100% | 52¢ | $+90 | +90.5% |
| conviction | 17 | 9 | 4-5 | 44% | 62¢ | $-199 | -14.2% |
| follow:BreakTheBank | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| fade_money | 1 | 1 | 0-1 | 0% | 48¢ | $-100 | -100.0% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | — | 1-0 (+90%) | — | — |
| crowd_3 | — | 1-1 (-26%) | 0-1 (-100%) | — |
| money_and_crowd | — | — | — | — |
| unanimous_2 | — | 4-3 (+1%) | 3-1 (+1%) | — |
| whale_100k | — | 1-0 (+90%) | — | — |
| conviction | — | 3-5 (-24%) | 3-1 (+2%) | 1-0 (+6%) |
| follow:BreakTheBank | — | — | — | — |
| fade_money | — | 0-1 (-100%) | — | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| AnonymousUsername | 20 | 10 | 8-2 | $+507 | +26.7% |
| nigiri99 | 16 | 2 | 2-0 | $+284 | +94.6% |
| Robloxlegend2008 | 3 | 2 | 1-1 | $+130 | +43.4% |
| keeptheblueflag | 16 | 11 | 7-4 | $+32 | +2.4% |
| surfandturf | 1 | 1 | 0-1 | $-100 | -100.0% |
| CUTJALENHURTS | 5 | 1 | 0-1 | $-100 | -100.0% |
| 0x2c33 | 10 | 7 | 3-4 | $-233 | -25.9% |
| Flaznorp | 93 | 20 | 7-13 | $-694 | -10.2% |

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

- conviction: Kennesaw State vs. Tulsa: O/U 53.5 → Over @ 56¢ [keeptheblueflag] — open
- unanimous_2: Kennesaw State vs. Tulsa: O/U 53.5 → Over @ 56¢ — open
- conviction: Hurricanes vs. Blue Jackets → Hurricanes @ 70¢ [keeptheblueflag] — open
- conviction: Lightning vs. Penguins → Lightning @ 56¢ [keeptheblueflag] — open
- unanimous_2: Lightning vs. Penguins → Lightning @ 56¢ — open
- unanimous_2: Knicks vs. Rockets → Rockets @ 52¢ — lost (-100)
- crowd_3: Knicks vs. Rockets → Rockets @ 52¢ — lost (-100)
- unanimous_2: Pelicans vs. Lakers → Lakers @ 72¢ — won (+38)
- unanimous_2: Spread: Lakers (-6.5) → Lakers @ 55¢ — won (+83)
- unanimous_2: Spread: Rockets (-1.5) → Knicks @ 52¢ — won (+90)
- conviction: Spread: Tottenham Hotspur FC (-1.5) → Hull City AFC @ 72¢ [Flaznorp] — won (+40)
- conviction: Hull City AFC vs. Tottenham Hotspur FC: O/U 5.5 → Under @ 94¢ [Flaznorp] — won (+6)
- conviction: Will RC Celta de Vigo win on 2026-12-14? → No @ 62¢ [Flaznorp] — won (+63)
- crowd_3: Will RCD Espanyol de Barcelona win on 2026-12-14? → No @ 68¢ — won (+48)
- crowd_3: Will Hull City AFC win on 2026-12-14? → No @ 80¢ — lost (-100)
- conviction: Spread: Sport Lisboa e Benfica (-1.5) → SC Braga @ 54¢ [keeptheblueflag] — won (+87)
- unanimous_2: Spread: Tottenham Hotspur FC (-1.5) → Hull City AFC @ 74¢ — won (+36)
- conviction: Will RCD Espanyol de Barcelona win on 2026-12-14? → No @ 68¢ [Flaznorp] — won (+48)
- unanimous_2: Will RCD Espanyol de Barcelona win on 2026-12-14? → No @ 68¢ — won (+48)
- conviction: Wizards vs. Celtics → Celtics @ 72¢ [Flaznorp] — won (+38)
- conviction: Hull City AFC vs. Tottenham Hotspur FC: Both Teams to Score → Yes @ 52¢ [Flaznorp] — lost (-100)
- unanimous_2: Hull City AFC vs. Tottenham Hotspur FC: Both Teams to Score → Yes @ 52¢ — lost (-100)
- conviction: CD Eldense vs. FC Andorra: O/U 2.5 → Under @ 56¢ [keeptheblueflag] — lost (-100)
- unanimous_2: Oilers vs. Canadiens → Canadiens @ 50¢ — won (+98)
- conviction: Will Atalanta BC win on 2026-12-14? → No @ 46¢ [Flaznorp] — lost (-100)

_Paper trading only. Small samples are noisy; treat early results with caution._