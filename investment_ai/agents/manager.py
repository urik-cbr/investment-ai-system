from pathlib import Path
from typing import Any
from investment_ai.agents.base import BaseAgent
from investment_ai.data.portfolio_loader import load_portfolio_snapshot
from investment_ai.reports.daily_report import generate_daily_report
from investment_ai.schemas.recommendation import FundingItem, Recommendation
from investment_ai.config.settings import REPORTS_DIR

MOCK_RECOMMENDATION = Recommendation(
    ticker="ZS",
    final_action="BUY",
    amount_usd=3000,
    confidence=76,
    risk_level="medium",
    time_horizon="2-8 weeks",
    funding_plan=[
        FundingItem(source="monthly_budget", amount_usd=1000),
        FundingItem(source="trim_position", ticker="AAPL", amount_usd=1000, reason="Lower expected near-term upside."),
        FundingItem(source="trim_position", ticker="QUANTUM_BASKET", amount_usd=1000, reason="Sector currently in hold mode."),
    ],
    main_reason="Large post-earnings drop appears overdone relative to fundamentals.",
    main_risk="The market may be correctly repricing slower growth.",
    why_not="Recovery may take longer than expected, and valuation may still be high.",
    portfolio_impact_summary="Cybersecurity exposure increases moderately; cash decreases by $1,000.",
    review_dates=["7_days", "30_days", "90_days"],
    user_required_action="Approve / Reject / Modify",
)


class ManagerAgent(BaseAgent):
    name = "ManagerAgent"

    def run(self, input_data: dict[str, Any]) -> dict[str, Any]:
        # TODO: Phase 4 — wire full agent pipeline (Scanner → Analyst → Technical → Portfolio → Critic → Decision)
        raise NotImplementedError("ManagerAgent.run() is not implemented until Phase 4.")

    def run_mock_daily_report(self) -> Path:
        snapshot = load_portfolio_snapshot()
        REPORTS_DIR.mkdir(exist_ok=True)
        output_path = REPORTS_DIR / "daily_report_mock.md"
        return generate_daily_report(snapshot, [MOCK_RECOMMENDATION], output_path=output_path)
