from investment_ai.config.settings import DB_URL, DATA_DIR, REPORTS_DIR, RISK_RULES


def test_db_url_is_sqlite():
    assert DB_URL.startswith("sqlite:///")


def test_data_dir_name():
    assert DATA_DIR.name == "data"


def test_reports_dir_name():
    assert REPORTS_DIR.name == "reports"


def test_risk_rules_keys():
    required = {
        "max_single_position_pct",
        "max_sector_concentration_pct",
        "large_recommendation_threshold_usd",
        "min_cash_reserve_pct",
    }
    assert required.issubset(RISK_RULES.keys())
