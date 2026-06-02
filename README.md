# Investment AI System — V1

A personal AI investment system that acts as a portfolio operator, not a stock picker.

> AI recommends. User decides.

---

## Status

Phase 1 — Project skeleton complete.  
Agents, market data integration, and live recommendations are not yet implemented.

---

## Requirements

- Python 3.11+

---

## Install

```bash
py -m pip install -e ".[dev]"
```

---

## Usage

### Initialize the database

```bash
py -m investment_ai.cli.main init-db
```

Creates `investment_ai.db` with all tables.

### Validate input files

```bash
py -m investment_ai.cli.main validate-inputs
```

Loads and validates `data/user_profile.json` and `data/portfolio_snapshot.json`.

### Generate a mock daily report

```bash
py -m investment_ai.cli.main mock-report
```

Writes a mock recommendation report to `reports/daily_report_mock.md`.

---

## Run tests

```bash
py -m pytest -v
```

---

## Project structure

```
investment_ai/
  agents/         BaseAgent, ManagerAgent
  cli/            CLI entry points (init-db, validate-inputs, mock-report)
  config/         Settings and risk rules
  data/           JSON loaders (user profile, portfolio snapshot)
  db/             SQLAlchemy base, session, init_db
  models/         ORM models (PortfolioSnapshot, Position, Recommendation)
  providers/      Market data provider interface + mock implementation
  reports/        Daily report generator
  schemas/        Pydantic schemas (UserProfile, PortfolioSnapshot, Recommendation)

data/
  user_profile.json         Edit this to set your profile
  portfolio_snapshot.json   Edit this to set your portfolio

reports/                    Generated reports (git-ignored)
tests/                      Unit tests
docs/                       Architecture reference
```

---

## Input files

Edit these manually before running the system.

**`data/user_profile.json`** — risk tolerance, monthly budget, goals, allowed assets.

**`data/portfolio_snapshot.json`** — current positions, cash, monthly budget available.

---

## Architecture

See `docs/Architecture-V1-Full.md` for the full system design.

---

## Safety

- No real trading execution.
- No broker connection.
- No shorts, options, or leverage.
- All recommendations require explicit user approval.
