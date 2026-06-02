import json
from investment_ai.config.settings import PORTFOLIO_SNAPSHOT_FILE
from investment_ai.schemas.portfolio import PortfolioSnapshot


def load_portfolio_snapshot() -> PortfolioSnapshot:
    with open(PORTFOLIO_SNAPSHOT_FILE, encoding="utf-8") as f:
        data = json.load(f)
    return PortfolioSnapshot.model_validate(data)
