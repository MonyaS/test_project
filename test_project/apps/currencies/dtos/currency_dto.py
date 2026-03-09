from dataclasses import dataclass


@dataclass
class CurrencyRateDTO:
    currency_code: str  # Code in international format
    rate: float  # Float rate cost per 1 USD
