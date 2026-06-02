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


@pytest.fixture
def session(in_memory_engine):
    Session = sessionmaker(bind=in_memory_engine)
    with Session() as s:
        yield s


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


def test_insert_and_query_recommendation(session):
    from investment_ai.models.recommendation import Recommendation as RecModel

    rec = RecModel(
        ticker="ZS",
        final_action="BUY",
        amount_usd=3000.0,
        confidence=76,
        risk_level="medium",
        time_horizon="2-8 weeks",
        funding_plan=[
            {"source": "monthly_budget", "amount_usd": 1000},
            {"source": "trim_position", "ticker": "AAPL", "amount_usd": 1000},
        ],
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
    assert result.snapshot_id is None
    assert result.funding_plan[0]["source"] == "monthly_budget"


def test_snapshot_recommendation_relationship(session):
    from investment_ai.models.portfolio import PortfolioSnapshot, Position
    from investment_ai.models.recommendation import Recommendation as RecModel

    snap = PortfolioSnapshot(
        as_of="2026-06-02",
        cash_usd=8000.0,
        monthly_budget_available_usd=1000.0,
    )
    session.add(snap)
    session.flush()

    rec = RecModel(
        snapshot_id=snap.id,
        ticker="ZS",
        final_action="BUY",
        amount_usd=3000.0,
        confidence=76,
        risk_level="medium",
        time_horizon="2-8 weeks",
        funding_plan=[{"source": "monthly_budget", "amount_usd": 1000}],
        main_reason="Post-earnings drop.",
        main_risk="Slower growth.",
        why_not="Recovery takes longer.",
        portfolio_impact_summary="Cyber exposure up.",
        review_dates=["7_days"],
        user_required_action="Approve / Reject / Modify",
    )
    session.add(rec)
    session.commit()

    loaded_snap = session.get(PortfolioSnapshot, snap.id)
    assert len(loaded_snap.recommendations) == 1
    assert loaded_snap.recommendations[0].ticker == "ZS"

    loaded_rec = session.get(RecModel, rec.id)
    assert loaded_rec.snapshot_id == snap.id
    assert loaded_rec.snapshot.as_of == "2026-06-02"
