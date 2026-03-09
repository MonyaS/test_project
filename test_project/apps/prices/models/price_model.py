from django.db import models


class Price(models.Model):
    """
    Model for storing information about a price for certain product and store.
    """

    product = models.ForeignKey(
        "products.Product",
        on_delete=models.CASCADE,
        related_name="product_prices",
        verbose_name="Продукт",
    )
    store = models.ForeignKey(
        "stores.Store",
        on_delete=models.CASCADE,
        related_name="stores_prices",
        verbose_name="Магазин",
    )
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Ціна")
    created_at = models.DateField(auto_now_add=True, verbose_name="Дата")

    # Maybe add currency, as OneToOne or enum, if price in original store presented not in USD
    # For now it`s always USD

    def __str__(self):
        return f"{self.pk} - {self.product.title} {self.price}$"
