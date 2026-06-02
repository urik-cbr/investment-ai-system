import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from investment_ai.db.base import Base
import investment_ai.models  # noqa: register all ORM models


@pytest.fixture
def in_memory_engine():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    yield engine
    engine.dispose()


def test_tables_created(in_memory_engine):
    with in_memory_engine.connect() as conn:
        rows = conn.execute(
            text("SELECT name FROM sqlite_master WHERE type='table'")
        ).fetchall()
    table_names = {row[0] for row in rows}
    assert "portfolio_snapshots" in table_names
    assert "positions" in table_names
    assert "recommendations" in table_names
    assert "user_profile_metadata" in table_names


def test_insert_and_query_recommendation(in_memory_engine):
    from investment_ai.models.recommendation import Recommendation as RecModel

    Session = sessionmaker(bind=in_memory_engine)
    with Session() as session:
        rec = RecModel(
            ticker="ZS",
            final_action="BUY",
            amount_usd=3000.0,
            confidence=76,
            risk_level="medium",
            time_horizon="2-8 weeks",
            funding_plan=["1000 from monthly budget"],
            main_reason="Post-earnings drop.",
            main_risk="Slower growth repricing.",
            why_not="Recovery takes longer.",
            portfolio_impact_summary="Cyber exposure up.",
            review_dates=["7_days", "30_days"],
            user_required_action="Approve / Reject / Modify",
        )
        session.add(rec)
        session.commit()
        result = session.query(RecModel).filter_by(ticker="ZS").first()
        assert result is not None
        assert result.final_action == "BUY"
        assert result.confidence == 76
