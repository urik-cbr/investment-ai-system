# Claude Code Task — Phase 1

## Context

You are helping build a personal AI investment system called **Investment AI System V1**.

Read the architecture reference first:

- `docs/Architecture-V1-Full.md`

Important:

- Do not implement the full system.
- Implement Phase 1 only.
- If something is unclear, create TODO comments instead of making assumptions.
- Do not add real trading.
- Do not add broker integration.
- Do not add shorts, options, leverage, or auto-trading.
- Do not call real external APIs yet.

---

# Goal

Create a clean Python project skeleton that can support the future architecture.

Phase 1 should produce a working foundation, not the final product.

---

# Phase 1 Requirements

## 1. Project structure

Create a clean Python project structure.

Suggested structure:

```text
investment_ai/
  __init__.py

  cli/
    __init__.py
    main.py

  config/
    __init__.py
    settings.py

  data/
    __init__.py
    user_profile_loader.py
    portfolio_loader.py

  db/
    __init__.py
    base.py
    session.py
    init_db.py

  models/
    __init__.py
    user_profile.py
    portfolio.py
    recommendation.py

  schemas/
    __init__.py
    user_profile.py
    portfolio.py
    recommendation.py

  providers/
    __init__.py
    base.py
    mock_market_data_provider.py

  reports/
    __init__.py
    daily_report.py

  agents/
    __init__.py
    base.py
    manager.py

data/
  user_profile.json
  portfolio_snapshot.json

reports/

tests/
  test_config.py
  test_loaders.py
  test_db.py
  test_recommendation_schema.py

README.md
pyproject.toml
```

You may improve this structure if you have a clear reason, but keep it simple.

---

## 2. Use Python

Use Python as the implementation language.

Use type hints.

Prefer simple, readable code.

---

## 3. Use SQLite

Create SQLite database initialization.

Do not use PostgreSQL in Phase 1.

The database should be easy to reset locally.

---

## 4. Use SQLAlchemy or SQLModel

Choose either SQLAlchemy or SQLModel.

Use it consistently.

Create only the minimal models needed for Phase 1:

- User profile metadata if useful
- Portfolio snapshot
- Position
- Recommendation

Do not create every future table yet unless needed for clean architecture.

---

## 5. Use Pydantic

Use Pydantic for data validation.

Create schemas for:

- UserProfile
- InvestmentGoal
- PortfolioSnapshot
- Position
- Recommendation

---

## 6. Manual JSON input files

Create example files:

- `data/user_profile.json`
- `data/portfolio_snapshot.json`

The app must be able to load and validate them.

Example user profile:

```json
{
  "base_currency": "USD",
  "risk_tolerance": "medium",
  "investment_style": "opportunistic_long_bias",
  "monthly_budget_usd": 1000,
  "preferred_horizon": "weeks_to_months",
  "avoid": [
    "high_leverage",
    "options",
    "unknown_small_caps"
  ],
  "allowed_assets": [
    "stocks",
    "etfs",
    "bond_etfs",
    "cash"
  ],
  "goals": [
    {
      "name": "long_term_growth",
      "priority": "high"
    },
    {
      "name": "keep_cash_for_bear_market",
      "priority": "medium"
    }
  ]
}
```

Example portfolio snapshot:

```json
{
  "as_of": "2026-06-02",
  "cash_usd": 8000,
  "monthly_budget_available_usd": 1000,
  "positions": [
    {
      "ticker": "AAPL",
      "market_value_usd": 8000,
      "sector": "technology",
      "thesis": "Stable large cap, limited near-term upside"
    },
    {
      "ticker": "NVDA",
      "market_value_usd": 20000,
      "sector": "semiconductors",
      "thesis": "AI leader"
    },
    {
      "ticker": "ZS",
      "market_value_usd": 0,
      "sector": "cybersecurity",
      "thesis": "watchlist"
    }
  ]
}
```

---

## 7. Minimal CLI

Create a CLI entry point.

Required commands:

```bash
python -m investment_ai.cli.main init-db
python -m investment_ai.cli.main validate-inputs
python -m investment_ai.cli.main mock-report
```

Expected behavior:

### init-db

Creates the SQLite database and tables.

### validate-inputs

Loads and validates:

- `data/user_profile.json`
- `data/portfolio_snapshot.json`

Prints a clear success or validation error.

### mock-report

Creates a mock recommendation and writes a daily Markdown report to:

```text
reports/daily_report_mock.md
```

The report should include:

- Portfolio summary
- One mock recommendation
- Funding plan
- Why yes
- Why not
- Main risk
- User required action

---

## 8. Mock recommendation

Create a mock recommendation that follows this structure:

```json
{
  "ticker": "ZS",
  "final_action": "BUY",
  "amount_usd": 3000,
  "confidence": 76,
  "risk_level": "medium",
  "time_horizon": "2-8 weeks",
  "funding_plan": [
    "1000 from monthly budget",
    "1000 trim AAPL",
    "1000 trim quantum positions"
  ],
  "main_reason": "Large post-earnings drop appears overdone relative to fundamentals.",
  "main_risk": "The market may be correctly repricing slower growth.",
  "why_not": "Recovery may take longer than expected, and valuation may still be high.",
  "portfolio_impact_summary": "Cybersecurity exposure increases moderately; cash decreases by $1,000.",
  "review_dates": [
    "7_days",
    "30_days",
    "90_days"
  ],
  "user_required_action": "Approve / Reject / Modify"
}
```

Validate this with Pydantic.

---

## 9. Minimal Agent Skeleton

Create only minimal placeholder classes:

- BaseAgent
- ManagerAgent

Do not implement the internal agents yet.

ManagerAgent may have a placeholder method:

```python
run_mock_daily_report()
```

This method can call the mock report generator.

---

## 10. Unit tests

Add basic tests for:

- Loading user profile
- Loading portfolio snapshot
- Validating mock recommendation schema
- Initializing SQLite database
- Generating mock report

---

# Output Expected From You

After implementing, provide:

1. Directory tree
2. Explanation of key files
3. How to run:
   - install dependencies
   - initialize DB
   - validate inputs
   - generate mock report
   - run tests
4. Any TODOs you intentionally left for future phases

---

# Important

Do not overbuild.

Phase 1 is successful if I can run:

```bash
python -m investment_ai.cli.main init-db
python -m investment_ai.cli.main validate-inputs
python -m investment_ai.cli.main mock-report
pytest
```

and everything works.
