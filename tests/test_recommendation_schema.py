import pytest
from pydantic import ValidationError
from investment_ai.schemas.recommendation import Recommendation

VALID = {
    "ticker": "ZS",
    "final_action": "BUY",
    "amount_usd": 3000,
    "confidence": 76,
    "risk_level": "medium",
    "time_horizon": "2-8 weeks",
    "funding_plan": ["1000 from monthly budget", "1000 trim AAPL"],
    "main_reason": "Large post-earnings drop appears overdone.",
    "main_risk": "Market may be correctly repricing slower growth.",
    "why_not": "Recovery may take longer than expected.",
    "portfolio_impact_summary": "Cybersecurity exposure increases moderately.",
    "review_dates": ["7_days", "30_days", "90_days"],
    "user_required_action": "Approve / Reject / Modify",
}


def test_valid_recommendation():
    rec = Recommendation(**VALID)
    assert rec.ticker == "ZS"
    assert rec.final_action == "BUY"
    assert rec.confidence == 76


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


def test_empty_review_dates():
    with pytest.raises(ValidationError):
        Recommendation(**{**VALID, "review_dates": []})
