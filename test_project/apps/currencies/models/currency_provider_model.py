from django.db import models


class CurrencyProvider(models.Model):
    """
    Model for storing information about a currency rates provider.
    """

    title = models.CharField(max_length=255, verbose_name="Назва провайдера")
    description = models.TextField(verbose_name="Опис")
    link = models.URLField(verbose_name="Посилання на отримання курсу валют")

    def __str__(self):
        return f"{self.pk} - {self.title} "
