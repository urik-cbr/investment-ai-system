from typing import Literal
from pydantic import BaseModel, field_validator


class FundingItem(BaseModel):
    source: Literal["monthly_budget", "trim_position", "sell_position", "cash"]
    ticker: str | None = None
    amount_usd: float
    reason: str | None = None


class Recommendation(BaseModel):
    ticker: str
    final_action: Literal["BUY", "SELL", "TRIM", "HOLD", "WAIT", "ADD_TO_WATCHLIST"]
    amount_usd: float
    confidence: int
    risk_level: Literal["low", "medium", "high"]
    time_horizon: str
    funding_plan: list[FundingItem]
    main_reason: str
    main_risk: str
    why_not: str
    portfolio_impact_summary: str
    review_dates: list[str]
    user_required_action: str

    @field_validator("confidence")
    @classmethod
    def confidence_in_range(cls, v: int) -> int:
        if not 0 <= v <= 100:
            raise ValueError("confidence must be between 0 and 100")
        return v

    @field_validator("funding_plan")
    @classmethod
    def funding_plan_not_empty(cls, v: list[FundingItem]) -> list[FundingItem]:
        if not v:
            raise ValueError("funding_plan must not be empty")
        return v

    @field_validator("review_dates")
    @classmethod
    def review_dates_not_empty(cls, v: list[str]) -> list[str]:
        if not v:
            raise ValueError("review_dates must not be empty")
        return v
