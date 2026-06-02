from typing import Any
from investment_ai.providers.base import BaseMarketDataProvider


class MockMarketDataProvider(BaseMarketDataProvider):
    # TODO: Phase 3 — replace with real provider (Finnhub, Polygon, etc.)

    def get_price_history(self, ticker: str, period: str) -> list[dict[str, Any]]:
        return [
            {"date": "2026-05-26", "close": 140.0},
            {"date": "2026-05-27", "close": 138.5},
            {"date": "2026-05-28", "close": 120.0},
            {"date": "2026-05-29", "close": 117.5},
            {"date": "2026-06-02", "close": 115.0},
        ]

    def get_latest_price(self, ticker: str) -> float:
        mock_prices: dict[str, float] = {"ZS": 115.0, "AAPL": 200.0, "NVDA": 142.5}
        return mock_prices.get(ticker, 100.0)

    def get_recent_news(self, ticker: str, days: int) -> list[dict[str, Any]]:
        return [
            {
                "headline": f"{ticker} mock news headline",
                "date": "2026-06-02",
                "source": "mock",
            }
        ]

    def get_earnings_events(self, ticker: str) -> list[dict[str, Any]]:
        return []

    def get_company_snapshot(self, ticker: str) -> dict[str, Any]:
        return {"ticker": ticker, "sector": "technology", "market_cap": "large"}
