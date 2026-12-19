# Polymarket agreement experiment (paper money, $100 flat per bet)
Started Dec 14, 2026 · day 6 of 30 · 97 traders watched · updated Dec 19 19:30

Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.

| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |
|---|---|---|---|---|---|---|---|
| money_100k | 16 | 13 | 8-5 | 62% | 59¢ | $+62 | +4.4% |
| crowd_3 | 17 | 12 | 8-4 | 67% | 65¢ | $+136 | +10.4% |
| money_250k | 2 | 2 | 2-0 | 100% | 60¢ | $+159 | +79.5% |
| money_and_crowd | 5 | 4 | 4-0 | 100% | 77¢ | $+99 | +24.7% |
| unanimous_2 | 97 | 56 | 27-29 | 48% | 56¢ | $-97 | -1.2% |
| whale_100k | 19 | 14 | 11-3 | 79% | 59¢ | $+657 | +43.8% |
| conviction | 130 | 64 | 24-40 | 38% | 60¢ | $-2,189 | -22.6% |
| follow:BreakTheBank | 10 | 4 | 2-2 | 50% | 52¢ | $+255 | +28.3% |
| fade_money | 16 | 13 | 4-9 | 31% | 41¢ | $-262 | -18.7% |

**By price paid** (game W-L, ROI)

| Strategy | <40¢ | 40–70¢ | 70–90¢ | 90¢+ |
|---|---|---|---|---|
| money_100k | 0-1 (-100%) | 4-3 (+20%) | 5-1 (+3%) | — |
| crowd_3 | — | 4-2 (+33%) | 4-2 (-16%) | — |
| money_250k | — | 1-0 (+130%) | 1-0 (+29%) | — |
| money_and_crowd | — | — | 4-0 (+25%) | — |
| unanimous_2 | 4-6 (+12%) | 19-23 (-8%) | 11-1 (+16%) | 1-0 (+8%) |
| whale_100k | — | 8-2 (+67%) | 4-1 (-2%) | — |
| conviction | 3-5 (-2%) | 16-33 (-33%) | 15-4 (+1%) | 5-1 (-12%) |
| follow:BreakTheBank | 0-1 (-100%) | 2-2 (+48%) | 1-0 (+20%) | — |
| fade_money | 1-5 (-32%) | 3-4 (-15%) | 1-0 (+32%) | — |

**Per trader** (copying each watched trader's pre-game bets; traders with settled games)

| Trader | Bets | Games settled | Game W-L | Profit | ROI |
|---|---|---|---|---|---|
| nigiri99 | 181 | 74 | 50-24 | $+1,701 | +13.0% |
| cigarettes | 39 | 19 | 12-7 | $+944 | +27.8% |
| keeptheblueflag | 87 | 55 | 33-22 | $+807 | +11.4% |
| totoro3miyazaki | 11 | 9 | 7-2 | $+440 | +40.0% |
| VirIntrepidus | 7 | 3 | 2-1 | $+384 | +76.8% |
| BreakTheBank | 10 | 4 | 2-2 | $+255 | +28.3% |
| Sassy-Bucket | 2 | 1 | 1-0 | $+120 | +119.8% |
| 0x492442EaB586F242B53bDa | 1 | 1 | 1-0 | $+102 | +102.0% |
| AnonymousUsername | 35 | 22 | 13-9 | $+79 | +2.6% |
| CoffeeDespiser | 2 | 2 | 2-0 | $+46 | +22.9% |
| xtxpleasecallme | 3 | 1 | 0-0 | $-0 | -0.0% |
| surfandturf | 6 | 5 | 3-2 | $-7 | -1.3% |
| sinasinner | 3 | 2 | 1-1 | $-10 | -4.8% |
| pleaseletmealone | 3 | 1 | 0-1 | $-100 | -100.0% |
| fantasy7788 | 2 | 1 | 0-1 | $-100 | -100.0% |
| 0xBc43c8bfBC4d77c2FC9011 | 43 | 20 | 11-9 | $-150 | -4.7% |
| Robloxlegend2008 | 35 | 16 | 5-11 | $-384 | -11.3% |
| CUTJALENHURTS | 19 | 8 | 2-6 | $-548 | -60.9% |
| 0x2c33 | 87 | 54 | 25-29 | $-686 | -9.5% |
| Flaznorp | 479 | 181 | 80-101 | $-1,673 | -4.5% |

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
- conviction: Spread: Packers (-14.5) → Packers @ 46¢ [0xBc43c8bfBC4d77c2FC9011] — open
- unanimous_2: Spread: Packers (-14.5) → Packers @ 46¢ — open
- conviction: Calgary Flames vs. Florida Panthers → Florida Panthers @ 72¢ [nigiri99] — open
- unanimous_2: Calgary Flames vs. Florida Panthers → Florida Panthers @ 72¢ — open
- conviction: Spread: FC Barcelona (-4.5) → Real Sociedad de Fútbol @ 80¢ [Flaznorp] — open
- crowd_3: Liverpool FC vs. Tottenham Hotspur FC: O/U 2.5 → Over @ 68¢ — open
- conviction: Will Liverpool FC win on 2026-12-19? → No @ 46¢ [Flaznorp] — open
- follow:BreakTheBank: Will Liverpool FC win on 2026-12-19? → Yes @ 54¢ [BreakTheBank] — open
- conviction: Exact Score: Liverpool FC 3 - 2 Tottenham Hotspur FC? → No @ 95¢ [Flaznorp] — open
- conviction: Exact Score: RB Leipzig 0 - 0 BV Borussia 09 Dortmund? → No @ 98¢ [Flaznorp] — open
- conviction: Spread: Tottenham Hotspur FC (-2.5) → Liverpool FC @ 96¢ [Flaznorp] — open
- unanimous_2: FC Barcelona vs. Real Sociedad de Fútbol: O/U 4.5 → Under @ 52¢ — open
- fade_money: Iowa vs. Tennessee → Tennessee @ 64¢ — open
- unanimous_2: Iowa vs. Tennessee → Iowa @ 36¢ — open
- money_100k: Iowa vs. Tennessee → Iowa @ 36¢ — open

_Paper trading only. Small samples are noisy; treat early results with caution._