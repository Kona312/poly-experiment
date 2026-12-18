# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 5 of 30 · 95 traders watched · updated Dec 18 15:55

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 2 | 2 | 2-0 | 100% | 50¢ | $+206 | +102.8% |
| crowd_3 | 4 | 4 | 1-3 | 25% | 67¢ | $-252 | -63.0% |
| money_and_crowd | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| unanimous_2 | 38 | 23 | 11-12 | 48% | 55¢ | $-116 | -3.9% |
| whale_100k | 4 | 3 | 3-0 | 100% | 49¢ | $+296 | +98.7% |
| conviction | 41 | 26 | 10-16 | 38% | 59¢ | $-778 | -23.6% |
| follow:BreakTheBank | 0 | 0 | 0-0 | 0% | 0¢ | $+0 | +0.0% |
| fade_money | 2 | 2 | 0-2 | 0% | 50¢ | $-200 | -100.0% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | — | 2-0 (+103%) | — | — |
| crowd_3 | — | 1-2 (-51%) | 0-1 (-100%) | — |
| money_and_crowd | — | — | — | — |
| unanimous_2 | 1-3 (-35%) | 9-9 (-1%) | 4-1 (+7%) | — |
| whale_100k | — | 3-0 (+99%) | — | — |
| conviction | 1-0 (+160%) | 7-16 (-40%) | 5-1 (+11%) | 1-0 (+6%) |
| follow:BreakTheBank | — | — | — | — |
| fade_money | — | 0-2 (-100%) | — | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| cigarettes | 19 | 7 | 7-0 | $+1,286 | +128.6% |
| keeptheblueflag | 33 | 25 | 16-9 | $+367 | +12.6% |
| AnonymousUsername | 32 | 16 | 11-5 | $+314 | +12.6% |
| nigiri99 | 65 | 37 | 24-13 | $+222 | +4.0% |
| totoro3miyazaki | 2 | 2 | 2-0 | $+141 | +70.4% |
| Robloxlegend2008 | 3 | 2 | 1-1 | $+130 | +43.4% |
| sinasinner | 2 | 1 | 1-0 | $+90 | +90.5% |
| CoffeeDespiser | 2 | 1 | 1-0 | $+18 | +18.3% |
| pleaseletmealone | 3 | 1 | 0-1 | $-100 | -100.0% |
| surfandturf | 2 | 2 | 0-2 | $-200 | -100.0% |
| CUTJALENHURTS | 10 | 4 | 1-3 | $-254 | -63.5% |
| 0xBc43c8bfBC4d77c2FC9011 | 24 | 9 | 6-3 | $-289 | -16.0% |
| 0x2c33 | 36 | 22 | 10-12 | $-364 | -13.0% |
| Flaznorp | 230 | 76 | 31-45 | $-1,483 | -9.5% |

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

- unanimous_2: Cincinnati vs. Alabama → Alabama @ 86¢ — open
- unanimous_2: Will SS Lazio win on 2026-12-18? → No @ 54¢ — open
- unanimous_2: FC Dordrecht vs. FC Den Bosch: O/U 3.5 → Over @ 38¢ — open
- unanimous_2: RKC Waalwijk vs. Jong Ajax Amsterdam: O/U 4.5 → Over @ 30¢ — open
- conviction: Indiana vs. BYU → Indiana @ 52¢ [0x2c33] — open
- whale_100k: UConn vs. Florida Atlantic: O/U 67.5 → Under @ 46¢ [Sassy-Bucket] — open
- conviction: UConn vs. Florida Atlantic: O/U 67.5 → Over @ 55¢ [0x2c33] — open
- unanimous_2: US Lecce vs. FC Internazionale Milano: O/U 3.5 → Under @ 56¢ — open
- conviction: Spread: Heat (-10.5) → Heat @ 55¢ [keeptheblueflag] — open
- unanimous_2: Spread: Heat (-10.5) → Heat @ 55¢ — open
- unanimous_2: Will Leeds United FC win on 2026-12-19? → No @ 46¢ — open
- unanimous_2: Will Manchester City FC win on 2026-12-19? → Yes @ 78¢ — open
- conviction: Spread: Grizzlies (-5.5) → Rockets @ 72¢ [Flaznorp] — open
- conviction: Clippers vs. Heat → Heat @ 80¢ [nigiri99] — open
- conviction: Blues vs. Bruins → Bruins @ 57¢ [nigiri99] — lost (-100)
- conviction: 49ers vs. Chargers: O/U 50.5 → Over @ 50¢ [0x2c33] — won (+102)
- unanimous_2: Red Wings vs. Capitals → Red Wings @ 38¢ — won (+160)
- conviction: Spread: Trail Blazers (-2.5) → Trail Blazers @ 46¢ [keeptheblueflag] — won (+115)
- conviction: Spread: New Jersey Devils (-1.5) → New Jersey Devils @ 44¢ [keeptheblueflag] — lost (-100)
- unanimous_2: AS Monaco FC vs. Lincoln Red Imps FC: Both Teams to Score → Yes @ 36¢ — lost (-100)
- unanimous_2: Will KAA Gent win on 2026-12-17? → Yes @ 52¢ — won (+90)
- unanimous_2: Mavericks vs. 76ers → 76ers @ 74¢ — won (+34)
- whale_100k: 49ers vs. Chargers: O/U 50.5 → Over @ 52¢ [sinasinner] — won (+90)
- unanimous_2: Spread: Trail Blazers (-2.5) → Trail Blazers @ 48¢ — won (+111)
- conviction: Stars vs. Oilers → Oilers @ 52¢ [keeptheblueflag] — won (+94)

_Paper trading only. Small samples are noisy; treat early results with caution._