from typing import Literal
from pydantic import BaseModel


class InvestmentGoal(BaseModel):
    name: str
    priority: Literal["high", "medium", "low"]


class UserProfile(BaseModel):
    base_currency: str
    risk_tolerance: Literal["low", "medium", "high"]
    investment_style: str
    monthly_budget_usd: float
    preferred_horizon: str
    avoid: list[str]
    allowed_assets: list[str]
    goals: list[InvestmentGoal]
