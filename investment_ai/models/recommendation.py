from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, Float, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from investment_ai.db.base import Base

if TYPE_CHECKING:
    from investment_ai.models.portfolio import PortfolioSnapshot


class Recommendation(Base):
    __tablename__ = "recommendations"

    id: Mapped[int] = mapped_column(primary_key=True)
    snapshot_id: Mapped[int | None] = mapped_column(
        ForeignKey("portfolio_snapshots.id"), nullable=True
    )
    ticker: Mapped[str] = mapped_column(String(20))
    final_action: Mapped[str] = mapped_column(String(20))
    amount_usd: Mapped[float] = mapped_column(Float)
    confidence: Mapped[int] = mapped_column(Integer)
    risk_level: Mapped[str] = mapped_column(String(20))
    time_horizon: Mapped[str] = mapped_column(String(50))
    funding_plan: Mapped[list] = mapped_column(JSON)
    main_reason: Mapped[str] = mapped_column(String(1000))
    main_risk: Mapped[str] = mapped_column(String(1000))
    why_not: Mapped[str] = mapped_column(String(1000))
    portfolio_impact_summary: Mapped[str] = mapped_column(String(1000))
    review_dates: Mapped[list] = mapped_column(JSON)
    user_required_action: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(20), default="pending")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    snapshot: Mapped[PortfolioSnapshot | None] = relationship(
        "PortfolioSnapshot", back_populates="recommendations"
    )
