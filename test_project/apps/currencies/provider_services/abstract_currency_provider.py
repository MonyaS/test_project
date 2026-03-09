from abc import ABC, abstractmethod
from datetime import datetime, date
from typing import List

from apps.currencies.dtos import CurrencyRateDTO


class AbstractCurrencyProvider(ABC):
    """
    Abstract class for currency providers.
    """

    link: str

    @abstractmethod
    def get_rates(self, target_date: tuple[datetime, date, None] = None) -> List[CurrencyRateDTO]:
        """
        Must return a list of all available currencies for certain date.
        """
        raise NotImplementedError
