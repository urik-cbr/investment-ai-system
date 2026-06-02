from datetime import datetime, timezone
from sqlalchemy import DateTime, Float, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column
from investment_ai.db.base import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

    id: Mapped[int] = mapped_column(primary_key=True)
    ticker: Mapped[str] = mapped_column(String(20))
    final_action: Mapped[str] = mapped_column(String(20))
    amount_usd: Mapped[float] = mapped_column(Float)
    confidence: Mapped[int] = mapped_column(Integer)
    risk_level: Mapped[str] = mapped_column(String(20))
    time_horizon: Mapped[str] = mapped_column(String(50))
    funding_plan: Mapped[list] = mapped_column(JSON)
    main_reason: Mapped[str] = mapped_column(String(500))
    main_risk: Mapped[str] = mapped_column(String(500))
    why_not: Mapped[str] = mapped_column(String(500))
    portfolio_impact_summary: Mapped[str] = mapped_column(String(500))
    review_dates: Mapped[list] = mapped_column(JSON)
    user_required_action: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(20), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
