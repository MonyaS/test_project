from datetime import datetime, date
from typing import List

import requests

from apps.currencies.dtos import CurrencyRateDTO
from .abstract_currency_provider import AbstractCurrencyProvider


class NationalUkrainianBankProvider(AbstractCurrencyProvider):
    """
    Abstract class for currency providers.
    """

    link = "https://bank.gov.ua/NBUStatService/v1/statdirectory/exchange?date={date}&json"
    currencies_list = []

    def get_rates(self, target_date: tuple[datetime, date, None] = None) -> List[CurrencyRateDTO]:
        if target_date is None:
            target_date = datetime.now()
        # Get response from bank api
        response = requests.get(self.link.format(date=target_date.strftime("%Y%m%d")))
        response.raise_for_status()
        # example of data response
        # [
        #     {
        #         "r030": 12, "txt": "Алжирський динар", "rate": 0.33282, "cc": "DZD", "exchangedate": "09.03.2026",
        #         "special": null
        #     }
        #     ......
        # ]
        data = response.json()
        self.currencies_list = []
        for currency in data:
            self.currencies_list.append(
                CurrencyRateDTO(
                    rate=currency["rate"], currency_code=currency["cc"].lower()
                )
            )
        return self.currencies_list

    def recalculate_rates(self):
        """
        Recalculates all rates to USD rate
        """
        usd_rate = next(
            item.rate for item in self.currencies_list if item.currency_code == "usd"
        )

        for item in self.currencies_list:
            item.rate = round(item.rate / usd_rate, 5)
