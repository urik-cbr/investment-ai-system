from abc import ABC, abstractmethod
from typing import Any


class BaseMarketDataProvider(ABC):
    @abstractmethod
    def get_price_history(self, ticker: str, period: str) -> list[dict[str, Any]]:
        ...

    @abstractmethod
    def get_latest_price(self, ticker: str) -> float:
        ...

    @abstractmethod
    def get_recent_news(self, ticker: str, days: int) -> list[dict[str, Any]]:
        ...

    @abstractmethod
    def get_earnings_events(self, ticker: str) -> list[dict[str, Any]]:
        ...

    @abstractmethod
    def get_company_snapshot(self, ticker: str) -> dict[str, Any]:
        ...
