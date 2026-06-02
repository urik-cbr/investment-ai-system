from __future__ import annotations

from datetime import datetime, timezone
from typing import TYPE_CHECKING
from sqlalchemy import DateTime, Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from investment_ai.db.base import Base

if TYPE_CHECKING:
    from investment_ai.models.recommendation import Recommendation


class PortfolioSnapshot(Base):
    __tablename__ = "portfolio_snapshots"

    id: Mapped[int] = mapped_column(primary_key=True)
    as_of: Mapped[str] = mapped_column(String(20))
    cash_usd: Mapped[float] = mapped_column(Float)
    monthly_budget_available_usd: Mapped[float] = mapped_column(Float)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))

    positions: Mapped[list[Position]] = relationship(
        back_populates="snapshot", cascade="all, delete-orphan"
    )
    recommendations: Mapped[list[Recommendation]] = relationship(
        "Recommendation", back_populates="snapshot"
    )


class Position(Base):
    __tablename__ = "positions"

    id: Mapped[int] = mapped_column(primary_key=True)
    snapshot_id: Mapped[int] = mapped_column(ForeignKey("portfolio_snapshots.id"))
    ticker: Mapped[str] = mapped_column(String(20))
    market_value_usd: Mapped[float] = mapped_column(Float)
    sector: Mapped[str] = mapped_column(String(100))
    thesis: Mapped[str] = mapped_column(String(500))

    snapshot: Mapped[PortfolioSnapshot] = relationship(back_populates="positions")
