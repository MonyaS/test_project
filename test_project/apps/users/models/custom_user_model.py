from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.contrib.auth.models import PermissionsMixin
from django.db import models


class UserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("Email must be set")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password, **extra_fields):

        return self.create_user(email, password, **extra_fields)


class CustomUser(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField(unique=True, verbose_name="Єлектронна пошта")
    first_name = models.CharField(max_length=100, verbose_name="Ім'я")
    last_name = models.CharField(max_length=100, verbose_name="Прізвише")
    middle_name = models.CharField(
        max_length=100, blank=True, null=True, verbose_name="Побатькове"
    )
    phone_number = models.CharField(
        max_length=20, blank=True, null=True, verbose_name="Номер телефона"
    )

    products = models.ManyToManyField(
        "products.Product",
        related_name="tracking_users",
        verbose_name="Продукти",
    )
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["first_name", "last_name"]

    objects = UserManager()

    class Meta:
        # Default ordering: First by last name, then by first name
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return f"({self.pk}){self.email} {self.first_name} {self.last_name}"
