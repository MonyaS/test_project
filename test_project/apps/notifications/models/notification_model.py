from django.db import models


class UserNotification(models.Model):
    """
    Model for storing information about a currency rates provider.
    """

    user = models.ForeignKey(
        "users.CustomUser",
        on_delete=models.CASCADE,
        related_name="users_notifications",
        verbose_name="Користува",
    )
    product = models.ForeignKey(
        "products.Product",
        on_delete=models.CASCADE,
        related_name="product_notifications",
        verbose_name="Користува",
    )
    tracking_price = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Ціна"
    )

    def __str__(self):
        return f"{self.pk} - {self.user.pk} {self.product.pk} ({self.tracking_price})"
