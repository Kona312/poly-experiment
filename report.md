# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 6 of 30 · 97 traders watched · updated Dec 19 16:36

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 15 | 12 | 7-5 | 58% | 60¢ | $+39 | +3.0% |
| crowd_3 | 15 | 11 | 7-4 | 64% | 65¢ | $+113 | +9.4% |
| money_250k | 2 | 2 | 2-0 | 100% | 60¢ | $+159 | +79.5% |
| money_and_crowd | 5 | 3 | 3-0 | 100% | 77¢ | $+76 | +25.4% |
| unanimous_2 | 90 | 48 | 23-25 | 48% | 55¢ | $-46 | -0.7% |
| whale_100k | 16 | 13 | 10-3 | 77% | 59¢ | $+634 | +45.3% |
| conviction | 116 | 56 | 21-35 | 38% | 58¢ | $-1,944 | -23.4% |
| follow:BreakTheBank | 9 | 4 | 2-2 | 50% | 52¢ | $+255 | +28.3% |
| fade_money | 15 | 12 | 4-8 | 33% | 39¢ | $-162 | -12.5% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 0-1 (-100%) | 4-3 (+20%) | 4-1 (-1%) | — |
| crowd_3 | — | 4-2 (+33%) | 3-2 (-24%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | — | 3-0 (+25%) | — |
| unanimous_2 | 4-5 (+24%) | 17-20 (-9%) | 9-1 (+15%) | — |
| whale_100k | — | 8-2 (+67%) | 3-1 (-8%) | — |
| conviction | 3-3 (+31%) | 13-30 (-35%) | 12-4 (-3%) | 3-1 (-21%) |
| follow:BreakTheBank | 0-1 (-100%) | 2-2 (+48%) | 1-0 (+20%) | — |
| fade_money | 1-4 (-18%) | 3-4 (-15%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| nigiri99 | 165 | 70 | 48-22 | $+1,815 | +14.4% |
| cigarettes | 39 | 16 | 11-5 | $+1,098 | +37.8% |
| keeptheblueflag | 82 | 49 | 29-20 | $+671 | +10.3% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| VirIntrepidus | 5 | 3 | 2-1 | $+384 | +76.8% |
| BreakTheBank | 9 | 4 | 2-2 | $+255 | +28.3% |
| Sassy-Bucket | 2 | 1 | 1-0 | $+120 | +119.8% |
| 0x492442EaB586F242B53bDa | 1 | 1 | 1-0 | $+102 | +102.0% |
| AnonymousUsername | 34 | 20 | 12-8 | $+32 | +1.1% |
| CoffeeDespiser | 2 | 1 | 1-0 | $+18 | +18.3% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| sinasinner | 2 | 2 | 1-1 | $-10 | -4.8% |
| surfandturf | 6 | 4 | 2-2 | $-29 | -7.3% |
| pleaseletmealone | 3 | 1 | 0-1 | $-100 | -100.0% |
| fantasy7788 | 1 | 1 | 0-1 | $-100 | -100.0% |
| 0xBc43c8bfBC4d77c2FC9011 | 41 | 20 | 11-9 | $-150 | -4.7% |
| Robloxlegend2008 | 35 | 16 | 5-11 | $-384 | -11.3% |
| CUTJALENHURTS | 16 | 8 | 2-6 | $-548 | -60.9% |
| Flaznorp | 434 | 138 | 63-75 | $-689 | -2.5% |
| 0x2c33 | 84 | 40 | 16-24 | $-993 | -17.7% |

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

- conviction: Spread: Tottenham Hotspur FC (-3.5) → Liverpool FC @ 99¢ [Flaznorp] — open
- unanimous_2: Liverpool FC vs. Tottenham Hotspur FC: O/U 3.5 → Over @ 46¢ — open
- unanimous_2: Cercle Brugge vs. SV Zulte Waregem: O/U 2.5 → Under @ 44¢ — open
- conviction: Iowa vs. Tennessee: O/U 38.5 → Over @ 44¢ [keeptheblueflag] — open
- unanimous_2: Spread: Tennessee (-3.5) → Iowa @ 50¢ — open
- conviction: Liverpool FC vs. Tottenham Hotspur FC: O/U 3.5 → Over @ 44¢ [Flaznorp] — open
- unanimous_2: Spread: Bears (-3.5) → Bills @ 72¢ — open
- fade_money: Bears vs. Bills → Bears @ 38¢ — open
- conviction: Bears vs. Bills → Bills @ 62¢ [0xBc43c8bfBC4d77c2FC9011] — open
- whale_100k: Bears vs. Bills → Bills @ 62¢ [0xBc43c8bfBC4d77c2FC9011] — open
- unanimous_2: Bears vs. Bills → Bills @ 62¢ — open
- money_and_crowd: Bears vs. Bills → Bills @ 62¢ — open
- crowd_3: Bears vs. Bills → Bills @ 62¢ — open
- money_100k: Bears vs. Bills → Bills @ 62¢ — open
- conviction: Iowa vs. Tennessee → Iowa @ 36¢ [0x2c33] — open
- unanimous_2: Boston Bruins vs. New Jersey Devils → Boston Bruins @ 38¢ — open
- conviction: Grasshopper Club Zurich vs. FC Luzern: O/U 3.5 → Over @ 56¢ [keeptheblueflag] — open
- unanimous_2: Spread: Texas (-17.5) → Texas @ 50¢ — open
- conviction: Liverpool FC vs. Tottenham Hotspur FC: O/U 2.5 → Over @ 64¢ [Flaznorp] — open
- conviction: Iowa vs. Tennessee: O/U 36.5 → Under @ 46¢ [keeptheblueflag] — open
- unanimous_2: Will Manchester City FC vs. Hull City AFC end in a draw? → No @ 88¢ — open
- unanimous_2: Will Hull City AFC win on 2026-12-19? → No @ 92¢ — open
- fade_money: Will Manchester City FC win on 2026-12-19? → No @ 18¢ — open
- whale_100k: Will Manchester City FC win on 2026-12-19? → Yes @ 82¢ [surfandturf] — open
- money_and_crowd: Will Manchester City FC win on 2026-12-19? → Yes @ 82¢ — open

_Paper trading only. Small samples are noisy; treat early results with caution._