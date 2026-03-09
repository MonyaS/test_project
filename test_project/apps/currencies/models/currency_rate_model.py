from django.core.validators import MinValueValidator
from django.db import models


class CurrencyRate(models.Model):
    """
    Model for storing information about a rate from certain currency to USD.
    """

    rate = models.FloatField(
        validators=[MinValueValidator(0.0)], verbose_name="Ціна за 1 USD"
    )
    provider = models.ForeignKey(
        "currencies.CurrencyProvider",
        on_delete=models.CASCADE,
        related_name="provider_rates",
        verbose_name="Провайде",
    )
    date = models.DateField(auto_now_add=True, verbose_name="Дата")

    # Can be replaced with OnetoOne field to currency table for storing additional information
    currency_code = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.pk} - {self.provider} {self.currency_code} ({self.rate})"
