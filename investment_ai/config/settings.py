from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
REPORTS_DIR = BASE_DIR / "reports"
DB_PATH = BASE_DIR / "investment_ai.db"
DB_URL = f"sqlite:///{DB_PATH}"

USER_PROFILE_FILE = DATA_DIR / "user_profile.json"
PORTFOLIO_SNAPSHOT_FILE = DATA_DIR / "portfolio_snapshot.json"

RISK_RULES = {
    "max_single_position_pct": 30.0,
    "max_sector_concentration_pct": 40.0,
    "large_recommendation_threshold_usd": 5000.0,
    "min_cash_reserve_pct": 10.0,
}
