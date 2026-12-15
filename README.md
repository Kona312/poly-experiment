# Polymarket agreement experiment (paper trading)

30-day paper-money test of which kind of top-trader agreement wins on Polymarket sports markets.
Read-only: it reads Polymarket's public data and records simulated $100 bets. It never places real bets.

- Scoreboard: [report.md](report.md) (updated every run)
- Runs every 30 minutes via GitHub Actions (`.github/workflows/scan.yml`)
- Optional phone alerts: set the `NTFY_TOPIC` repository secret to a private ntfy.sh topic name
