#!/usr/bin/env python3
"""30-day PAPER-TRADING experiment: which kind of top-trader agreement wins?

Read-only. Uses Polymarket's public data + gamma APIs. Places NO real bets:
every "bet" is a simulated $100 stake recorded in a local SQLite file.

Run modes:
  experiment.py run      # one scan: detect signals, record paper bets, settle finished games
  experiment.py report   # print the scoreboard (also written to report.md)
  experiment.py export   # write positions.csv (full trader log) and bets.csv for analysis
"""
import json, re, sqlite3, statistics, sys, time, urllib.request, urllib.parse
from datetime import datetime, timezone, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE / "experiment.db"
REPORT = HERE / "report.md"
DATA = "https://data-api.polymarket.com/v2"
GAMMA = "https://gamma-api.polymarket.com"
UA = {"User-Agent": "poly-paper-experiment/1.1"}
DURATION_DAYS = 30
STAKE = 100.0
MIN_POSITION = 500.0       # ignore positions smaller than this (USDC cost)
MONTHLY_DEPTH = 80         # leaderboard rows scanned (~50 real traders after skipping glitch wallets)
CONVICTION_MULT = 3.0      # conviction = net bet >= 3x the trader's median open position...
CONVICTION_MIN = 5_000.0   # ...and at least $5K
PRICE_BUCKETS = [(0, .40, "<40¢"), (.40, .70, "40–70¢"), (.70, .90, "70–90¢"), (.90, 1.01, "90¢+")]

# Regulars followed in earlier summaries; always watched alongside the leaderboards.
SEED_WALLETS = {
    "0xf0318c32136c2db7fec88b84869aee6a1106c80c": "BreakTheBank",
    "0x0d6a1ada6d7ff785ab4b7263d9ce8e2baa85aa98": "keeptheblueflag",
    "0x2c335066fe58fe9237c3d3dc7b275c2a034a0563": "0x2c33",
    "0xdc41c39b95453c943174f369926018f6963bdd7e": "nigiri99",
    "0xf68a281980f8c13828e84e147e3822381d6e5b1b": "CUTJALENHURTS",
    "0x821dab0565ebf5b327f51db06223fdcfe01acf16": "Flaznorp",
}

STRATEGIES = {
    "money_100k":      "Side has >= $100K more watched-trader money than the other side",
    "crowd_3":         "3+ watched traders on a side, and more traders than the other side",
    "money_250k":      "Side has >= $250K more watched-trader money than the other side",
    "money_and_crowd": "money_100k and crowd_3 at once",
    "unanimous_2":     "2+ watched traders on a side and nobody on the other side",
    "whale_100k":      "Any single watched trader has >= $100K on the side",
    "conviction":      f"A trader's bet is >= {CONVICTION_MULT:.0f}x their own median position (and >= ${CONVICTION_MIN/1000:.0f}K)",
    "follow:BreakTheBank": "Copy every BreakTheBank pre-game bet",
    "fade_money":      "CONTROL: bet AGAINST the money_100k side",
}
# "pre:" variants: the same rules judged only on the state ~10 min before kickoff (ignores early money that left)
PRE_WINDOW_MIN = 12
PRE_BASE = ["money_100k", "money_250k", "crowd_3", "money_and_crowd", "whale_100k", "follow:BreakTheBank"]
STRATEGIES.update({f"pre:{k}": f"{STRATEGIES[k]} — judged ~10 min before kickoff" for k in PRE_BASE})


# Phone alerts (ntfy) only for the rarer, bigger signals; every strategy still runs in the experiment.
ALERT_STRATEGIES = {"pre:money_250k", "pre:money_and_crowd", "pre:follow:BreakTheBank"}  # alerts only ~10 min pre-kickoff


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def db():
    c = sqlite3.connect(DB)
    cols = [r[1] for r in c.execute("PRAGMA table_info(bets)")]
    if cols and "event_slug" not in cols:  # v1 schema (no bets had been placed) -> rebuild
        if c.execute("SELECT COUNT(*) FROM bets").fetchone()[0] == 0:
            c.execute("DROP TABLE bets")
    c.executescript("""
    CREATE TABLE IF NOT EXISTS meta(k TEXT PRIMARY KEY, v TEXT);
    CREATE TABLE IF NOT EXISTS wallets(addr TEXT PRIMARY KEY, name TEXT);
    CREATE TABLE IF NOT EXISTS bets(
        strategy TEXT, condition_id TEXT, outcome_index INT, outcome TEXT, title TEXT, event_slug TEXT,
        game_start TEXT, price REAL, n_side INT, n_other INT, usd_side REAL, usd_other REAL, trader TEXT,
        placed_at TEXT, status TEXT DEFAULT 'open', pnl REAL,
        PRIMARY KEY(strategy, condition_id));
    CREATE TABLE IF NOT EXISTS markets(condition_id TEXT PRIMARY KEY, game_start TEXT, json TEXT);
    CREATE TABLE IF NOT EXISTS positions(
        trader TEXT, wallet TEXT, condition_id TEXT, outcome_index INT, outcome TEXT, title TEXT, event_slug TEXT,
        game_start TEXT, first_seen TEXT, last_seen TEXT, cost_first REAL, cost_last REAL, cost_max REAL,
        avg_price_first REAL, avg_price_last REAL, mkt_price_first REAL, mkt_price_last REAL, n_scans INT,
        result REAL, PRIMARY KEY(trader, condition_id, outcome_index));
    """)
    if not c.execute("SELECT v FROM meta WHERE k='start'").fetchone():
        c.execute("INSERT INTO meta VALUES('start', ?)", (datetime.now(timezone.utc).isoformat(),))
    c.commit()
    return c


def now():
    return datetime.now(timezone.utc)


def parse_ts(s):
    """Lenient UTC timestamp parser (gamma mixes '2026-12-14 01:20:00+00' and ISO with fractions)."""
    if not s:
        return None
    m = re.match(r"(\d{4})-(\d\d)-(\d\d)[T ](\d\d):(\d\d)(?::(\d\d))?", s)
    if not m:
        return None
    y, mo, d, h, mi, se = (int(x or 0) for x in m.groups())
    return datetime(y, mo, d, h, mi, se, tzinfo=timezone.utc)


def leaderboard(period, depth):
    rows, q = [], {"time_period": period, "limit": 20}
    while len(rows) < depth:
        d = get(f"{DATA}/leaderboard?" + urllib.parse.urlencode(q))
        rows += d.get("data", [])
        cur = d.get("pagination", {}).get("next_cursor")
        if not cur or not d.get("data"):
            break
        q = {"time_period": period, "limit": 20, "cursor": cur}
    return rows[:depth]


def watchlist(c):
    wl = dict(SEED_WALLETS)
    for period, depth in (("week", 20), ("month", MONTHLY_DEPTH)):
        try:
            for row in leaderboard(period, depth):
                if row.get("volume", 0) > 0:  # skip the zero-volume glitch wallets
                    wl.setdefault(row["user_id"].lower(), row["user_name"][:24])
        except Exception as e:
            print(f"  ! leaderboard {period}: {e}")
    for addr, name in c.execute("SELECT addr, name FROM wallets"):
        wl.setdefault(addr, name)  # keep watching anyone seen earlier in the experiment
    return wl


def open_positions(addr):
    out, cursor = [], None
    for _ in range(6):
        q = {"user": addr, "limit": 500}
        if cursor:
            q["cursor"] = cursor
        d = get(f"{DATA}/positions?" + urllib.parse.urlencode(q))
        rows = d.get("data", [])
        out += [p for p in rows if p.get("status") == "OPEN"]
        pg = d.get("pagination", {})
        if not pg.get("has_more") or not rows or rows[-1].get("current_value", 0) < MIN_POSITION:
            break
        cursor = pg.get("next_cursor")
    return out


def market_info(c, cids):
    need = [x for x in cids if not c.execute("SELECT 1 FROM markets WHERE condition_id=?", (x,)).fetchone()]
    for i in range(0, len(need), 40):
        chunk = need[i:i + 40]
        q = "&".join("condition_ids=" + x for x in chunk)
        for m in get(f"{GAMMA}/markets?{q}&limit=100"):
            c.execute("INSERT OR REPLACE INTO markets VALUES(?,?,?)",
                      (m["conditionId"], m.get("gameStartTime"), json.dumps({"q": m.get("question")})))
        for x in chunk:  # remember misses so we don't refetch
            c.execute("INSERT OR IGNORE INTO markets VALUES(?,?,?)", (x, None, "{}"))
    c.commit()
    out = {}
    for i in range(0, len(cids), 500):
        chunk = cids[i:i + 500]
        out.update(c.execute(f"SELECT condition_id, game_start FROM markets WHERE condition_id IN "
                             f"({','.join('?' * len(chunk))})", chunk).fetchall())
    return out


def scan(c):
    wl = watchlist(c)
    for a, n in wl.items():
        c.execute("INSERT OR IGNORE INTO wallets VALUES(?,?)", (a, n))
    c.commit()
    print(f"  watching {len(wl)} traders")
    book, label, median, raw, avgp = {}, {}, {}, [], {}
    for addr, name in wl.items():
        try:
            pos = open_positions(addr)
        except Exception as e:
            print(f"  ! skip {name}: {e}")
            continue
        sizes = []
        for p in pos:
            cost = p.get("total_cost_usdc") or p.get("current_value") or 0
            if cost < MIN_POSITION:
                continue
            sizes.append(cost)
            raw.append((name, addr, p, cost))
            avgp[(p["condition_id"], p["outcome_index"], name)] = p.get("avg_price")
            cid, oi = p["condition_id"], p["outcome_index"]
            book.setdefault(cid, {}).setdefault(oi, {})
            book[cid][oi][name] = book[cid][oi].get(name, 0) + cost
            label[(cid, oi)] = (p["outcome"], p["title"], p.get("current_price"), p.get("event_slug"))
            label.setdefault((cid, 1 - oi), (p.get("opposite_outcome"), p["title"], None, p.get("event_slug")))
        median[name] = statistics.median(sizes) if sizes else 0
    if not book:
        return 0
    starts = market_info(c, list(book))
    new, alerts = 0, []
    # full log: every watched trader's pre-game sports position (gross, not netted), first + latest snapshot
    ts = now().isoformat()
    for name, addr, p, cost in raw:
        gs = parse_ts(starts.get(p["condition_id"]))
        if not gs or gs <= now():
            continue
        c.execute("""INSERT INTO positions VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,1,NULL)
            ON CONFLICT(trader, condition_id, outcome_index) DO UPDATE SET last_seen=excluded.last_seen,
            cost_last=excluded.cost_last, cost_max=MAX(cost_max, excluded.cost_last),
            avg_price_last=excluded.avg_price_last, mkt_price_last=excluded.mkt_price_last, n_scans=n_scans+1""",
                  (name, addr, p["condition_id"], p["outcome_index"], p["outcome"], p["title"],
                   p.get("event_slug") or p["condition_id"], gs.isoformat(), ts, ts, cost, cost, cost,
                   p.get("avg_price"), p.get("avg_price"), p.get("current_price"), p.get("current_price")))
    for cid, sides in book.items():
        gs = parse_ts(starts.get(cid))
        if not gs or gs <= now():  # sports games only (have a start time), not yet started
            continue
        # a trader on both sides counts only on their bigger side, with the net amount
        for t in set(sides.get(0, {})) & set(sides.get(1, {})):
            a, b = sides[0][t], sides[1][t]
            if a >= b:
                sides[0][t] = a - b; del sides[1][t]
            else:
                sides[1][t] = b - a; del sides[0][t]
        for oi in (0, 1):
            me, other = sides.get(oi, {}), sides.get(1 - oi, {})
            me = {t: v for t, v in me.items() if v >= MIN_POSITION}
            other = {t: v for t, v in other.items() if v >= MIN_POSITION}
            usd_me, usd_ot = sum(me.values()), sum(other.values())
            n_me, n_ot = len(me), len(other)
            if n_me == 0:
                continue
            fired = []  # (strategy, side, trader)
            money = usd_me - usd_ot >= 100_000
            crowd = n_me >= 3 and n_me > n_ot
            if money: fired.append(("money_100k", oi, None))
            if usd_me - usd_ot >= 250_000: fired.append(("money_250k", oi, None))
            if crowd: fired.append(("crowd_3", oi, None))
            if money and crowd: fired.append(("money_and_crowd", oi, None))
            if n_me >= 2 and n_ot == 0: fired.append(("unanimous_2", oi, None))
            big = max(me, key=me.get)
            if me[big] >= 100_000: fired.append(("whale_100k", oi, big))
            conv = [t for t, v in me.items() if v >= max(CONVICTION_MIN, CONVICTION_MULT * median.get(t, 0))]
            if conv: fired.append(("conviction", oi, max(conv, key=me.get)))
            if money: fired.append(("fade_money", 1 - oi, None))
            for t in me:  # per-trader record (follow:<name>) for every watched trader
                fired.append((f"follow:{t}", oi, t))
            if gs <= now() + timedelta(minutes=PRE_WINDOW_MIN):  # kickoff is close: judge on the current state
                fired += [(f"pre:{st}", sd, tr) for st, sd, tr in list(fired) if st in PRE_BASE]
            for strat, side, trader in fired:
                outcome, title, price, slug = label.get((cid, side), (None, None, None, None))
                if price is None:  # opposite side price = 1 - our side's price
                    p0 = label.get((cid, 1 - side), (None, None, None, None))[2]
                    price = round(1 - p0, 4) if p0 is not None else None
                if not price or price <= 0.01 or price >= 0.99:
                    continue
                same = side == oi
                cur = c.execute(
                    "INSERT OR IGNORE INTO bets(strategy,condition_id,outcome_index,outcome,title,event_slug,game_start,"
                    "price,n_side,n_other,usd_side,usd_other,trader,placed_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                    (strat, cid, side, outcome, title, slug or cid, gs.isoformat(), price,
                     n_me if same else n_ot, n_ot if same else n_me,
                     usd_me if same else usd_ot, usd_ot if same else usd_me, trader, now().isoformat()))
                if cur.rowcount:
                    new += 1
                    if not strat.startswith("follow:") or strat in STRATEGIES:
                        print(f"  + {strat:20s} {title} -> {outcome} @ {price:.3f}")
                        if strat in ALERT_STRATEGIES:
                            mine, theirs = (me, other) if same else (other, me)
                            alerts.append(alert_text(strat, title, outcome, price, gs, slug, cid, side,
                                                     mine, theirs, avgp, label))
    c.commit()
    notify(alerts)
    # wake the loop ~10 min before the next kickoff if that comes before the regular 15-min scan
    t0 = now().timestamp()
    kicks = sorted({parse_ts(starts.get(x)).timestamp() for x in book if parse_ts(starts.get(x))})
    cands = [k - 600 for k in kicks if k - 600 > t0 + 60]
    (HERE / ".next_wake").write_text(str(int(min([t0 + 900] + cands))))
    return new


def usd(x):
    return f"${x / 1e6:.2f}M" if x >= 1e6 else f"${x / 1e3:.0f}K" if x >= 10e3 else f"${x / 1e3:.1f}K"


def alert_text(strat, title, outcome, price, gs, slug, cid, side, mine, theirs, avgp, label):
    """Multi-line alert block: pick, price, kickoff (ET), who is on each side and their entry prices, link."""
    from zoneinfo import ZoneInfo
    et = gs.astimezone(ZoneInfo("America/New_York"))
    start = et.strftime("%a %b %d, %I:%M %p ET").replace(" 0", " ")
    start += f" (in {max(0, round((gs - now()).total_seconds() / 60))} min)"
    other_outcome = label.get((cid, 1 - side), (None,))[0] or "other side"
    def who(d, s):
        top = sorted(d.items(), key=lambda kv: -kv[1])[:4]
        parts = []
        for t, v in top:
            a = avgp.get((cid, s, t))
            parts.append(f"{t} {usd(v)}" + (f" (avg {a * 100:.0f}¢)" if a else ""))
        more = f" +{len(d) - 4} more" if len(d) > 4 else ""
        return ", ".join(parts) + more
    lines = [f"[{strat}] {title}",
             f"Pick: {outcome} @ {price * 100:.0f}¢ · kickoff {start}",
             f"On {outcome}: {len(mine)} trader(s), {usd(sum(mine.values()))} — {who(mine, side)}"]
    lines.append(f"On {other_outcome}: " + (f"{len(theirs)} trader(s), {usd(sum(theirs.values()))} — "
                                            f"{who(theirs, 1 - side)}" if theirs else "nobody"))
    if slug:
        lines.append(f"https://polymarket.com/event/{slug}")
    return "\n".join(lines)


def notify(blocks):
    """Optional phone push via ntfy.sh when NTFY_TOPIC is set (paper signals only, not advice)."""
    import os
    topic = os.environ.get("NTFY_TOPIC")
    if not topic or not blocks:
        return
    body = "\n\n".join(blocks[:8]) + (f"\n\n...and {len(blocks) - 8} more" if len(blocks) > 8 else "")
    first = blocks[0].split("\n")[0]
    title = ("Kickoff soon: " + first) if len(blocks) == 1 else f"Kickoff soon: {len(blocks)} signals — {first}"
    try:
        req = urllib.request.Request(f"https://ntfy.sh/{topic}", data=body[:3900].encode(),
                                     headers={"Title": title.encode("ascii", "ignore").decode()[:200], **UA})
        urllib.request.urlopen(req, timeout=15).read()
    except Exception as e:
        print(f"  ! notify failed: {e}")


def settle(c):
    t = now().isoformat()
    cids = [r[0] for r in c.execute("SELECT DISTINCT condition_id FROM bets WHERE status='open' AND game_start < ? "
                                    "UNION SELECT DISTINCT condition_id FROM positions WHERE result IS NULL "
                                    "AND game_start < ?", (t, t))]
    for i in range(0, len(cids), 40):
        chunk = cids[i:i + 40]
        q = "&".join("condition_ids=" + x for x in chunk)
        for m in get(f"{GAMMA}/markets?{q}&limit=100&closed=true"):
            if not m.get("closed"):
                continue
            prices = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
            if len(prices) != 2:
                continue
            for oi in (0, 1):
                c.execute("UPDATE positions SET result=? WHERE condition_id=? AND outcome_index=?",
                          (prices[oi], m["conditionId"], oi))
            for strat, oi, price in c.execute("SELECT strategy, outcome_index, price FROM bets WHERE condition_id=? "
                                              "AND status='open'", (m["conditionId"],)).fetchall():
                payout = STAKE / price * prices[oi]  # 1.0 win, 0.0 loss, 0.5 split/void
                status = "won" if prices[oi] > 0.99 else "lost" if prices[oi] < 0.01 else "push"
                c.execute("UPDATE bets SET status=?, pnl=? WHERE strategy=? AND condition_id=?",
                          (status, round(payout - STAKE, 2), strat, m["conditionId"]))
    c.commit()


def stats(c, strat, where="", args=()):
    """Per-game scoring: all of a strategy's bets on one game (moneyline, spreads, totals) = one data point."""
    total = c.execute(f"SELECT COUNT(*) FROM bets WHERE strategy=? {where}", (strat, *args)).fetchone()[0]
    rows = c.execute(f"SELECT event_slug, SUM(pnl), COUNT(*) FROM bets WHERE strategy=? AND status!='open' {where} "
                     "GROUP BY event_slug", (strat, *args)).fetchall()
    gw = sum(1 for r in rows if r[1] > 0.5)
    gl = sum(1 for r in rows if r[1] < -0.5)
    pnl = sum(r[1] for r in rows)
    nbets = sum(r[2] for r in rows)
    roi = 100 * pnl / (nbets * STAKE) if nbets else 0
    return total, len(rows), gw, gl, pnl, roi


def report(c):
    start = parse_ts(c.execute("SELECT v FROM meta WHERE k='start'").fetchone()[0])
    nw = c.execute("SELECT COUNT(*) FROM wallets").fetchone()[0]
    L = [f"# Polymarket agreement experiment (paper money, ${STAKE:.0f} flat per bet)",
         f"Started {start:%b %d, %Y} · day {(now() - start).days + 1} of {DURATION_DAYS} · {nw} traders watched · "
         f"updated {datetime.now():%b %d %H:%M}", "",
         "Scored **per game**: all of a strategy's bets on one game (winner, spreads, totals) count as one result.", ""]

    def tables(strats, label):
        out = ["| Strategy | Bets | Games settled | Game W-L | Game win % | Avg price | Profit | ROI |",
               "|---|---|---|---|---|---|---|---|"]
        for s in strats:
            total, g, gw, gl, pnl, roi = stats(c, s)
            avg = c.execute("SELECT AVG(price) FROM bets WHERE strategy=?", (s,)).fetchone()[0] or 0
            out.append(f"| {label(s)} | {total} | {g} | {gw}-{gl} | {(100 * gw / (gw + gl)) if gw + gl else 0:.0f}% | "
                       f"{avg * 100:.0f}¢ | ${pnl:+,.0f} | {roi:+.1f}% |")
        out += ["", "By price paid (game W-L, ROI)", "",
                "| Strategy | " + " | ".join(b[2] for b in PRICE_BUCKETS) + " |",
                "|---|" + "---|" * len(PRICE_BUCKETS)]
        for s in strats:
            cells = []
            for lo, hi, _ in PRICE_BUCKETS:
                total, g, gw, gl, pnl, roi = stats(c, s, "AND price>=? AND price<?", (lo, hi))
                cells.append(f"{gw}-{gl} ({roi:+.0f}%)" if g else "—")
            out.append(f"| {label(s)} | " + " | ".join(cells) + " |")
        return out

    pre = [s for s in STRATEGIES if s.startswith("pre:")]
    early = [s for s in STRATEGIES if not s.startswith("pre:")]
    L += ["## Kickoff versions — judged ~10 min before kickoff (what your alerts use)",
          "⭐ = sends you a notification. Started Dec 20.", ""]
    L += tables(pre, lambda s: s[4:] + (" ⭐" if s in ALERT_STRATEGIES else ""))
    L += ["", "## Background: first-signal versions — bet recorded the first time the rule was met (can be hours early)",
          "Bigger sample (since Dec 14); use only as a rough cross-check.", ""]
    L += tables(early, lambda s: s)

    L += ["", "## Per trader (background: copying each watched trader's pre-game bets, first-signal timing)", "",
          "| Trader | Bets | Games settled | Game W-L | Profit | ROI |", "|---|---|---|---|---|---|"]
    trows = []
    for (s,) in c.execute("SELECT DISTINCT strategy FROM bets WHERE strategy LIKE 'follow:%'").fetchall():
        total, g, gw, gl, pnl, roi = stats(c, s)
        if g:
            trows.append((pnl, f"| {s[7:]} | {total} | {g} | {gw}-{gl} | ${pnl:+,.0f} | {roi:+.1f}% |"))
    L += [r for _, r in sorted(trows, reverse=True)] or ["| (none settled yet) | | | | | |"]

    L += ["", "**Strategies**"] + [f"- `{k}`: {v}" for k, v in STRATEGIES.items()]
    L += ["", "**Most recent paper bets** (excluding per-trader copies)", ""]
    for r in c.execute("SELECT strategy, title, outcome, price, status, pnl, trader FROM bets "
                       "WHERE strategy NOT LIKE 'follow:%' OR strategy='follow:BreakTheBank' "
                       "ORDER BY placed_at DESC LIMIT 25"):
        L.append(f"- {r[0]}: {r[1]} → {r[2]} @ {r[3] * 100:.0f}¢" + (f" [{r[6]}]" if r[6] else "")
                 + f" — {r[4]}" + (f" ({r[5]:+.0f})" if r[5] is not None else ""))
    L += ["", "_Paper trading only. Small samples are noisy; treat early results with caution._"]
    REPORT.write_text("\n".join(L))
    return "\n".join(L)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "run"
    c = db()
    if mode == "export":  # CSVs for end-of-month analysis
        import csv
        for table in ("positions", "bets"):
            cur = c.execute(f"SELECT * FROM {table}")
            with open(HERE / f"{table}.csv", "w", newline="") as f:
                w = csv.writer(f); w.writerow([d[0] for d in cur.description]); w.writerows(cur)
            print(f"wrote {table}.csv")
        return
    if mode == "report":
        print(report(c)); return
    start = parse_ts(c.execute("SELECT v FROM meta WHERE k='start'").fetchone()[0])
    print(f"[{datetime.now():%Y-%m-%d %H:%M}] scan")
    if now() < start + timedelta(days=DURATION_DAYS):
        print(f"  new paper bets: {scan(c)}")
    else:
        print("  30-day window over: settling only")
    settle(c)
    report(c)


if __name__ == "__main__":
    main()
