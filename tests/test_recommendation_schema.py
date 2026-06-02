import pytest
from pydantic import ValidationError
from investment_ai.schemas.recommendation import FundingItem, Recommendation

VALID = {
    "ticker": "ZS",
    "final_action": "BUY",
    "amount_usd": 3000,
    "confidence": 76,
    "risk_level": "medium",
    "time_horizon": "2-8 weeks",
    "funding_plan": [
        {"source": "monthly_budget", "amount_usd": 1000},
        {"source": "trim_position", "ticker": "AAPL", "amount_usd": 1000, "reason": "Lower upside."},
    ],
    "main_reason": "Large post-earnings drop appears overdone.",
    "main_risk": "Market may be correctly repricing slower growth.",
    "why_not": "Recovery may take longer than expected.",
    "portfolio_impact_summary": "Cybersecurity exposure increases moderately.",
    "review_dates": ["7_days", "30_days", "90_days"],
    "user_required_action": "Approve / Reject / Modify",
}


# --- FundingItem ---

def test_funding_item_monthly_budget():
    item = FundingItem(source="monthly_budget", amount_usd=1000)
    assert item.ticker is None
    assert item.reason is None


def test_funding_item_trim_position():
    item = FundingItem(source="trim_position", ticker="AAPL", amount_usd=1000, reason="Lower upside.")
    assert item.ticker == "AAPL"
    assert item.reason == "Lower upside."


def test_funding_item_invalid_source():
    with pytest.raises(ValidationError):
        FundingItem(source="borrow", amount_usd=1000)


def test_funding_item_all_valid_sources():
    for source in ("monthly_budget", "trim_position", "sell_position", "cash"):
        item = FundingItem(source=source, amount_usd=500)
        assert item.source == source


# --- Recommendation ---

def test_valid_recommendation():
    rec = Recommendation(**VALID)
    assert rec.ticker == "ZS"
    assert rec.final_action == "BUY"
    assert rec.confidence == 76
    assert len(rec.funding_plan) == 2
    assert rec.funding_plan[0].source == "monthly_budget"
    assert rec.funding_plan[1].ticker == "AAPL"


def test_all_allowed_actions():
    for action in ("BUY", "SELL", "TRIM", "HOLD", "WAIT", "ADD_TO_WATCHLIST"):
        rec = Recommendation(**{**VALID, "final_action": action})
        assert rec.final_action == action


def test_disallowed_action_short():
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "final_action": "SHORT"})


def test_disallowed_action_options():
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "final_action": "OPTIONS"})


def test_confidence_too_high():
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "confidence": 101})


def test_confidence_negative():
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "confidence": -1})


def test_empty_funding_plan():
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "funding_plan": []})


def test_invalid_funding_item_in_plan():
    bad_plan = [{"source": "borrow", "amount_usd": 1000}]
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "funding_plan": bad_plan})


def test_empty_review_dates():
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "review_dates": []})
