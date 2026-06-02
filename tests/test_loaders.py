import pytest
from pathlib import Path
from investment_ai.data.user_profile_loader import load_user_profile
from investment_ai.data.portfolio_loader import load_portfolio_snapshot
from investment_ai.reports.daily_report import generate_daily_report
from investment_ai.schemas.recommendation import FundingItem, Recommendation
from investment_ai.agents.manager import ManagerAgent

SAMPLE_REC = Recommendation(
    ticker="ZS",
    final_action="BUY",
    amount_usd=3000,
    confidence=76,
    risk_level="medium",
    time_horizon="2-8 weeks",
    funding_plan=[
        FundingItem(source="monthly_budget", amount_usd=1000),
        FundingItem(source="trim_position", ticker="AAPL", amount_usd=1000, reason="Lower upside."),
    ],
    main_reason="Large post-earnings drop appears overdone.",
    main_risk="Market may be correctly repricing slower growth.",
    why_not="Recovery may take longer than expected.",
    portfolio_impact_summary="Cybersecurity exposure increases moderately.",
    review_dates=["7_days", "30_days", "90_days"],
    user_required_action="Approve / Reject / Modify",
)


def test_load_user_profile():
    profile = load_user_profile()
    assert profile.base_currency == "USD"
    assert profile.risk_tolerance == "medium"
    assert profile.monthly_budget_usd == 1000
    assert len(profile.goals) >= 1


def test_load_portfolio_snapshot():
    snapshot = load_portfolio_snapshot()
    assert snapshot.cash_usd == 8000
    assert snapshot.monthly_budget_available_usd == 1000
    assert len(snapshot.positions) == 3


def test_portfolio_positions_have_required_fields():
    snapshot = load_portfolio_snapshot()
    for pos in snapshot.positions:
        assert pos.ticker
        assert pos.sector
        assert pos.thesis is not None


def test_generate_mock_report(tmp_path: Path):
    snapshot = load_portfolio_snapshot()
    out = tmp_path / "report.md"
    path = generate_daily_report(snapshot, [SAMPLE_REC], output_path=out)
    assert path.exists()
    content = path.read_text(encoding="utf-8")
    assert "ZS" in content
    assert "BUY" in content
    assert "Large post-earnings drop" in content
    assert "Approve / Reject / Modify" in content
    assert "monthly budget" in content
    assert "trim AAPL" in content


def test_manager_agent_run_raises_not_implemented():
    agent = ManagerAgent()
    with pytest.raises(NotImplementedError):
        agent.run({})
