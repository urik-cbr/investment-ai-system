from datetime import datetime, timezone
from sqlalchemy import DateTime, Float, String
from sqlalchemy.orm import Mapped, mapped_column
from investment_ai.db.base import Base


class UserProfileMetadata(Base):
    __tablename__ = "user_profile_metadata"

    id: Mapped[int] = mapped_column(primary_key=True)
    loaded_at: Mapped[datetime] = mapped_column(DateTime, default=lambda: datetime.now(timezone.utc))
    risk_tolerance: Mapped[str] = mapped_column(String(20))
    monthly_budget_usd: Mapped[float] = mapped_column(Float)
