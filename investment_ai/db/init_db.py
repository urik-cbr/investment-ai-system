from investment_ai.db.base import Base
from investment_ai.db.session import engine
from investment_ai.models import PortfolioSnapshot, Position, Recommendation, UserProfileMetadata  # noqa: ensure models registered


def init_db() -> None:
    Base.metadata.create_all(engine)
