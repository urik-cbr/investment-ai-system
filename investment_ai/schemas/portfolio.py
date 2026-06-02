from pydantic import BaseModel


class Position(BaseModel):
    ticker: str
    market_value_usd: float
    sector: str
    thesis: str


class PortfolioSnapshot(BaseModel):
    as_of: str
    cash_usd: float
    monthly_budget_available_usd: float
    positions: list[Position]
