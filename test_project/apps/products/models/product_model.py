from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from simple_history.models import HistoricalRecords


class Product(models.Model):
    """
    Model for storing information about a product.
    """

    title = models.CharField(max_length=255, verbose_name="Назва")
    description = models.TextField(
        max_length=500, blank=True, null=True, verbose_name="Опис товару"
    )

    # Category can be separate models for optimization; or can be an Enum
    category = models.CharField(max_length=100, db_index=True, verbose_name="Категорія")

    rating = models.FloatField(
        validators=[MinValueValidator(0), MaxValueValidator(5)],
        blank=True,
        null=True,
        verbose_name="Рейтинг",
    )
    brand = models.CharField(
        max_length=100, null=True, blank=True, db_index=True, verbose_name="Бренд"
    )
    sku = models.CharField(
        max_length=100, unique=True, verbose_name="Унікальний ідентифікатор"
    )

    # Additional Simple history field
    # If history of a product is not needed can be disabled for optimization
    history = HistoricalRecords()

    def __str__(self):
        return f"{self.pk} - {self.title} {self.brand}"
