from django.db import models


class Store(models.Model):
    """
    Model for storing information about a product.
    """

    title = models.CharField(max_length=255, verbose_name="Назва магазину")
    description = models.TextField(verbose_name="Опис")
    link = models.URLField(verbose_name="Посилання на магазин")

    def __str__(self):
        return f"{self.pk} - {self.title} "
