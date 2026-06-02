# Investment AI System Architecture V1 Full

## Status

Version: V1 planning document  
Purpose: Architecture reference for Claude Code and for personal documentation  
Important: This document is a reference. Do not ask Claude Code to implement the full system in one step.

---

# 1. Project Goal

Build a personal AI investment system that acts as an **AI Portfolio Operator**, not merely a stock picker.

The system should identify market opportunities, analyze them, evaluate them against the user's portfolio, goals, monthly budget, risk profile, and investment preferences, then produce actionable portfolio recommendations.

The system must also store every recommendation, user decision, hypothesis, rejected alternative, and outcome so it can improve over time.

Core principle:

> The system does not recommend stocks.  
> The system recommends portfolio actions.

Example:

```text
Action: BUY
Ticker: ZS
Amount: $3,000

Funding:
- $1,000 from monthly investment budget
- $1,000 by trimming AAPL
- $1,000 by trimming quantum-related positions

Main reason:
Large post-earnings selloff may be exaggerated relative to fundamentals.

Main risk:
The market may be correctly repricing slower growth.

Review:
Track after 7 / 30 / 90 days.
```

---

# 2. V1 Scope

## Included in V1

- Manual portfolio input
- Manual user profile
- Monthly budget awareness
- Market event scanning
- Opportunity analysis
- Technical indicator analysis
- Portfolio-aware recommendations
- Critic / red-team review
- Final recommendation generation
- Internal paper portfolio tracking
- Learning / historian storage
- Improvement reports
- Daily Markdown reports
- Custom Claude Skills

## Not included in V1

- Real trading execution
- Direct broker connection
- External paper trading platform integration
- Shorts
- Options
- Leverage
- Fully automated trading
- Complex dashboard
- Mobile app

Safety principle:

```text
AI recommends.
User decides.
```

---

# 3. High-Level Architecture

```text
User
 ↓
Agent 0 — Manager / Orchestrator
 ↓
Internal Agents
 ↓
Data Layer / Skills Layer / Database / Paper Portfolio
 ↓
Daily Report / Recommendation / Learning / Improvement
```

The user only interacts with Agent 0.

All other agents are internal workers.

---

# 4. Agent 0 — Manager / Orchestrator

## Purpose

The Manager Agent is the single user-facing interface.

It understands user requests, runs workflows, coordinates internal agents, validates completeness, summarizes results, receives user decisions, and sends data to the Learning Agent.

## Responsibilities

- Understand user requests
- Run daily opportunity workflow
- Run single-ticker analysis workflow
- Load user profile
- Load portfolio snapshot
- Load monthly budget status
- Trigger internal agents in correct order
- Validate that required recommendation fields exist
- Present final recommendation to user
- Ask user to approve, reject, or modify
- Pass user decision to Learning Agent
- Produce daily, weekly, and monthly reports
- Prevent internal agents from being exposed directly to the user

## Non-responsibilities

- Does not deeply analyze stocks by itself
- Does not replace the Portfolio Manager
- Does not replace the Critic Agent
- Does not change system rules automatically
- Does not execute real trades

## Example user-facing commands

```text
Run today's opportunity scan.
Analyze ZS against my portfolio.
Why did you recommend trimming AAPL?
I approve this recommendation.
I reject this recommendation.
Create a weekly improvement report.
```

---

# 5. Agent 1 — Market Scanner

## Purpose

Find market events worth analyzing.

It does not recommend trades.

## Event types

- Large daily price drops
- Large daily price increases
- Earnings releases
- Guidance changes
- Major company news
- Product announcements
- Analyst upgrades / downgrades
- Sector momentum
- Watchlist stock movement

## Output schema

```json
{
  "ticker": "ZS",
  "event_type": "earnings_drop",
  "price_change_percent": -30,
  "event_summary": "Zscaler dropped sharply after earnings.",
  "why_interesting": "Large drop despite apparently positive fundamentals.",
  "priority": "high",
  "detected_at": "2026-06-02",
  "source_links": []
}
```

---

# 6. Agent 2 — Opportunity Analyst

## Purpose

Analyze whether a market event is a real investment opportunity.

This agent requires LLM reasoning.

## Responsibilities

- Understand what happened
- Determine whether the market reaction may be excessive
- Identify opportunity type
- Produce bull case
- Produce bear case
- Identify failure scenarios
- Estimate time horizon
- Estimate confidence
- Estimate risk level

## Output schema

```json
{
  "ticker": "ZS",
  "opportunity_type": "post_earnings_overreaction",
  "bull_case": [
    "Revenue is still growing.",
    "The company remains profitable.",
    "The selloff may be exaggerated."
  ],
  "bear_case": [
    "Growth expectations may be slowing.",
    "Valuation may still be expensive.",
    "Recovery may take longer than expected."
  ],
  "failure_scenarios": [
    "Next earnings confirms slower growth.",
    "The broader tech sector corrects.",
    "Recovery takes 12 months instead of weeks."
  ],
  "time_horizon": "2-8 weeks",
  "confidence": 74,
  "risk_level": "medium"
}
```

Important:

Agent 2 must always include a bear case and failure scenarios. A positive-only analysis is invalid.

---

# 7. Agent 3 — Technical / Indicator Analyst

## Purpose

Analyze technical indicators and chart signals.

In V1, most calculations should be deterministic code.  
The LLM may summarize the meaning of the indicators.

## Initial indicators

- RSI
- Moving average 20
- Moving average 50
- Moving average 200
- Volume change
- Price drop from recent high
- Basic trend
- Basic support / resistance
- Future custom user indicator

## Output schema

```json
{
  "ticker": "ZS",
  "rsi": 27,
  "moving_average_signal": "below_50_above_200",
  "trend": "downtrend_but_oversold",
  "volume_signal": "high_volume_selloff",
  "support_level": 115,
  "resistance_level": 145,
  "technical_score": 68,
  "summary": "The stock appears oversold, but reversal is not yet confirmed."
}
```

Important:

Agent 3 does not make buy/sell decisions alone.

---

# 8. Agent 4 — Portfolio Manager

## Purpose

Evaluate whether an opportunity fits the user's current portfolio, goals, risk profile, cash, monthly budget, and existing positions.

This is one of the most important agents.

## Responsibilities

- Analyze current portfolio exposure
- Check available cash
- Check monthly budget
- Evaluate sector concentration
- Evaluate single-position concentration
- Check risk alignment
- Check goal alignment
- Suggest funding source
- Suggest whether to buy, sell, trim, hold, wait, or add to watchlist
- Estimate portfolio impact

## Output schema

```json
{
  "portfolio_fit_score": 82,
  "recommended_action": "BUY",
  "recommended_amount_usd": 3000,
  "funding_plan": [
    {
      "source": "monthly_budget",
      "amount_usd": 1000
    },
    {
      "source": "trim_position",
      "ticker": "AAPL",
      "amount_usd": 1000,
      "reason": "Lower expected near-term upside."
    },
    {
      "source": "trim_position",
      "ticker": "QUANTUM_BASKET",
      "amount_usd": 1000,
      "reason": "Sector currently in hold mode."
    }
  ],
  "portfolio_impact": {
    "cash_change_usd": -1000,
    "sector_exposure_change": {
      "cybersecurity": "+2.5%"
    },
    "risk_change": "slightly_higher",
    "concentration_warning": false
  }
}
```

---

# 9. Agent 5 — Critic / Red Team Agent

## Purpose

Attack the recommendation thesis.

This agent must look for risks, weak assumptions, blind spots, and confirmation bias.

## Responsibilities

- Challenge the bull case
- Identify hidden risks
- Identify portfolio-level risks
- Identify macro / sector risks
- Identify valuation risks
- Identify user bias
- Suggest caution or rejection when needed

## Output schema

```json
{
  "main_objections": [
    "The stock may still be expensive after the drop.",
    "The market may be correctly repricing slower growth.",
    "The portfolio may become too concentrated in cybersecurity."
  ],
  "failure_scenarios": [
    "Recovery takes 12 months instead of 4 weeks.",
    "Next earnings confirms slowing growth.",
    "Tech sector corrects broadly."
  ],
  "critic_score": 62,
  "critic_recommendation": "PROCEED_WITH_CAUTION"
}
```

---

# 10. Agent 6 — Final Decision Agent

## Purpose

Combine all analysis into one clear structured recommendation.

This agent should not freely rethink everything from scratch.  
It should synthesize the outputs from the previous agents and apply risk rules.

## Allowed actions

```text
BUY
SELL
TRIM
HOLD
WAIT
ADD_TO_WATCHLIST
```

## Disallowed in V1

```text
SHORT
OPTIONS
LEVERAGE
AUTO_TRADE
```

## Output schema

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

---

# 11. Agent 7 — Learning / Historian Agent

## Purpose

Store the historical truth.

This agent should mostly be deterministic code and database operations.

It should not produce broad conclusions.

## Responsibilities

- Store market event
- Store opportunity analysis
- Store technical analysis
- Store portfolio analysis
- Store critic review
- Store final recommendation
- Store hypotheses
- Store rejected alternatives
- Store user decision
- Store actual action if different from recommendation
- Store paper trade
- Track 7 / 30 / 90 day outcomes

## Example record

```json
{
  "recommendation_id": "rec_001",
  "ticker": "ZS",
  "date": "2026-06-02",
  "recommended_action": "BUY",
  "recommended_amount_usd": 3000,
  "confidence": 76,
  "user_decision": "REJECTED",
  "actual_amount_usd": 0,
  "hypotheses": [
    {
      "name": "market_overreaction",
      "confidence": 82
    },
    {
      "name": "strong_fundamentals",
      "confidence": 78
    },
    {
      "name": "short_term_recovery",
      "confidence": 69
    }
  ],
  "rejected_options": [
    {
      "action": "WAIT",
      "reason": "Could wait for technical confirmation."
    },
    {
      "action": "BUY_SMALLER",
      "reason": "Risk could justify only $1,500."
    }
  ],
  "outcome_tracking": {
    "7d_return": null,
    "30d_return": null,
    "90d_return": null
  }
}
```

---

# 12. Agent 8 — Improvement Agent

## Purpose

Turn historical records into practical improvement suggestions.

This agent runs weekly or monthly.

It must not modify the system automatically.

It only produces recommendations for system improvements.

## Responsibilities

- Analyze past recommendations
- Analyze user accepted vs rejected recommendations
- Analyze outcomes by event type
- Analyze outcomes by sector
- Analyze outcomes by confidence level
- Analyze whether technical analysis helped
- Analyze whether critic warnings were useful
- Analyze whether portfolio funding decisions worked
- Suggest changes to scoring, prompts, rules, or weights
- Warn about insufficient sample size

## Output example

```markdown
# Monthly Improvement Report

## Finding 1
Post-earnings overreaction trades performed well.

Evidence:
- 12 recommendations
- 8 positive after 30 days
- Average return: +7.4%

Suggested change:
Increase the weight of the post_earnings_overreaction signal from 10% to 15%.

## Finding 2
Product announcement trades were weaker than expected.

Evidence:
- 9 recommendations
- 4 positive after 7 days
- Average return: -1.2%

Suggested change:
Require stronger volume confirmation before recommending large allocation.

## Caution
The sample size is still small. These suggestions should be reviewed manually.
```

---

# 13. Skills Layer

The system should include custom Claude Skills.

A Skill is not an agent.

```text
Agent = who performs the task.
Skill = how the task should be performed.
Tool = a technical capability such as fetching prices, saving to DB, or generating a report.
```

## Custom skills to create

### investment-opportunity-analysis-skill

Used by Agent 2.

Should include instructions for:

- Event interpretation
- Opportunity classification
- Bull case
- Bear case
- Failure scenarios
- Difference between good news and a good investment
- Confidence scoring

### technical-analysis-skill

Used by Agent 3.

Should include instructions for:

- RSI interpretation
- Moving average interpretation
- Volume interpretation
- Trend interpretation
- Oversold / overbought caution
- Avoiding technical-analysis overconfidence

### portfolio-allocation-skill

Used by Agent 4.

Should include instructions for:

- Portfolio fit
- Funding source selection
- Sector concentration
- Position concentration
- Monthly budget usage
- Goal alignment
- Risk alignment

### investment-red-team-skill

Used by Agent 5.

Should include instructions for:

- Attacking investment thesis
- Finding weak assumptions
- Finding blind spots
- Identifying confirmation bias
- Producing failure scenarios

### final-recommendation-skill

Used by Agent 6.

Should include instructions for:

- Synthesizing all analyses
- Producing strict recommendation schema
- Including why yes / why not
- Including funding plan
- Including portfolio impact
- Including review dates

### learning-review-skill

Used by Agent 8.

Should include instructions for:

- Reviewing historical recommendations
- Avoiding overfitting
- Warning about small sample sizes
- Turning evidence into practical improvement suggestions

---

# 14. Data Layer

Agents must not call external APIs directly.

Use this pattern:

```text
Agent -> Data Layer -> Provider
```

Not this:

```text
Agent -> Finnhub / Polygon / Alpaca / Broker API
```

## Required data-layer functions

```python
get_price_history(ticker: str, period: str)
get_latest_price(ticker: str)
get_recent_news(ticker: str, days: int)
get_earnings_events(ticker: str)
get_company_snapshot(ticker: str)
get_sector_performance(sector: str, period: str)
get_market_regime()
get_watchlist()
get_portfolio_snapshot()
get_user_profile()
save_market_event(event)
save_opportunity_analysis(analysis)
save_technical_analysis(analysis)
save_portfolio_analysis(analysis)
save_critic_review(review)
save_recommendation(recommendation)
save_user_decision(decision)
create_paper_trade(recommendation)
update_outcomes()
```

## Provider abstraction

External data providers should be replaceable.

Start with mock providers or simple API providers.

The agent layer should not need to change if a provider changes.

---

# 15. Internal Paper Portfolio

V1 must include internal paper tracking.

The system should track the hypothetical performance of every recommendation, even if the user rejects it.

## Track

- Entry price at recommendation time
- Recommended amount
- User decision
- Actual amount, if user modifies
- 7-day return
- 30-day return
- 90-day return
- Current status

## Example

```json
{
  "ticker": "NVDA",
  "recommendation_id": "rec_002",
  "recommended_action": "BUY",
  "entry_price": 142.5,
  "paper_amount_usd": 20000,
  "user_decision": "REJECTED",
  "actual_amount_usd": 0,
  "7d_return": 3.2,
  "30d_return": null,
  "90d_return": null
}
```

---

# 16. Database

Use SQLite for V1 unless there is a strong reason not to.

Design the schema so it can later migrate to PostgreSQL.

## Suggested tables

```text
user_profile
portfolio_snapshots
positions
market_events
opportunity_analyses
technical_analyses
portfolio_analyses
critic_reviews
recommendations
user_decisions
hypotheses
rejected_options
paper_trades
outcomes
improvement_reports
```

## Important principle

The system must store both:

```text
Final recommendation
```

and:

```text
Reasoning artifacts that led to the recommendation
```

This includes:

- Bull case
- Bear case
- Failure scenarios
- Hypotheses
- Rejected alternatives
- Critic objections

---

# 17. User Profile

V1 should include a manually editable user profile.

Example:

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

---

# 18. Portfolio Snapshot

V1 should use manual portfolio snapshots.

Example:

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

# 19. Daily Workflow

```text
1. Manager starts daily workflow.
2. Load user profile.
3. Load portfolio snapshot.
4. Load monthly budget status.
5. Market Scanner finds events.
6. Manager filters top events.
7. Opportunity Analyst analyzes selected events.
8. Technical Analyst analyzes indicators.
9. Portfolio Manager checks portfolio fit and funding.
10. Critic Agent challenges the recommendation.
11. Final Decision Agent creates final recommendation.
12. Manager creates daily Markdown report.
13. User approves / rejects / modifies recommendation.
14. Learning Agent records everything.
15. Paper Portfolio tracks hypothetical outcome.
16. Outcome tracker updates 7 / 30 / 90 day results.
17. Improvement Agent runs weekly or monthly.
```

---

# 20. Daily Report Format

```markdown
# Daily Investment AI Report
Date: 2026-06-02

## Portfolio Summary
Cash: $8,000
Monthly budget available: $1,000
Risk level: Medium
Market regime: Bullish / Neutral

## Opportunities Checked
- 24 market events scanned
- 5 passed initial filter
- 2 analyzed deeply
- 1 final recommendation

## Recommendation #1 — ZS

Action: BUY
Amount: $3,000
Confidence: 76/100
Risk: Medium
Time horizon: 2-8 weeks

Funding:
- $1,000 monthly budget
- $1,000 trim AAPL
- $1,000 trim quantum positions

Why:
Zscaler dropped sharply after earnings, but the selloff may be exaggerated relative to fundamentals.

Why not:
The market may be correctly repricing slower growth expectations.

Critic note:
Avoid oversized allocation because recovery may take longer than expected.

Portfolio impact:
- Cyber exposure: +2.5%
- Cash: -$1,000
- Risk: slightly higher

Required action:
Approve / Reject / Modify
```

---

# 21. Recommendation Quality Gate

A recommendation is not valid unless it includes:

```text
1. Action
2. Ticker
3. Amount
4. Funding source
5. Why yes
6. Why not
7. Main risk
8. Portfolio impact
9. Confidence
10. Review dates
11. User required action
```

If any field is missing, the Manager Agent must reject the recommendation and request completion from the relevant internal agent.

---

# 22. Risk Rules

V1 must enforce basic hard rules.

Examples:

```text
No real trade execution.
No shorts.
No options.
No leverage.
No recommendation may use 100% of available cash.
Every recommendation must include downside risk.
Every recommendation above a configurable amount requires an elevated warning.
Every recommendation increasing sector concentration above a configurable threshold requires a warning.
Every recommendation increasing single-stock concentration above a configurable threshold requires a warning.
```

These should be implemented as deterministic rules, not only LLM judgment.

---

# 23. Market Regime

V1 should include a simple market regime classification.

Allowed values:

```text
BULLISH
NEUTRAL
BEARISH
HIGH_VOLATILITY
```

This should influence recommendation sizing and risk level.

Examples:

```text
BULLISH:
Momentum and recovery trades may receive slightly higher sizing.

BEARISH:
Reduce sizing, preserve cash, prefer high-quality companies, avoid aggressive allocation.

HIGH_VOLATILITY:
Require stronger confirmation and reduce position sizes.
```

This does not need to be a complex forecasting model in V1.

---

# 24. Success Metrics

The system should track:

- Number of recommendations
- Number accepted
- Number rejected
- Number modified
- Average 7-day paper return
- Average 30-day paper return
- Average 90-day paper return
- Performance by opportunity type
- Performance by sector
- Performance by confidence bucket
- Performance by market regime
- Performance of accepted vs rejected recommendations
- Whether critic warnings predicted failures
- Whether technical analysis improved outcomes
- Whether portfolio funding decisions helped

---

# 25. Implementation Phases

## Phase 1 — Project skeleton

- Python project structure
- SQLite database initialization
- Config files
- Basic models / schemas
- Mock data providers
- Manual user profile
- Manual portfolio snapshot
- Minimal CLI
- Mock recommendation save
- Mock daily Markdown report

## Phase 2 — Core data models

- Portfolio snapshot model
- Position model
- Market event model
- Analysis models
- Recommendation model
- User decision model
- Paper trade model
- Outcome model
- Improvement report model

## Phase 3 — Data Layer

- Provider abstraction
- Mock market data provider
- Mock news provider
- Price history interface
- Latest price interface
- Portfolio loader
- User profile loader

## Phase 4 — Agent interfaces

- BaseAgent class
- Agent input/output schemas
- Agent 0 Manager skeleton
- Internal agent skeletons
- Strict JSON validation

## Phase 5 — Technical indicators

- RSI calculation
- Moving averages
- Volume change
- Trend score
- Technical analysis output

## Phase 6 — Recommendation workflow

- Run analysis on one manually provided ticker/event
- Generate opportunity analysis
- Generate technical analysis
- Generate portfolio fit analysis
- Generate critic review
- Generate final recommendation
- Save everything to DB

## Phase 7 — Paper tracking

- Create paper trade from recommendation
- Update 7 / 30 / 90 day outcomes
- Track rejected recommendations too

## Phase 8 — Reports

- Daily Markdown report
- Weekly improvement report
- Recommendation history report

## Phase 9 — Custom Skills

- Create skill folders
- Add SKILL.md files
- Wire skills into agent prompts
- Ensure skills are used only when relevant
