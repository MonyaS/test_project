from abc import ABC, abstractmethod

from apps.products.models import Product


class AbstractStoreService(ABC):
    """
    Abstract class for any of stores api`s.
    """

    # Link to store that must be same as store link in DB
    link = ""

    @abstractmethod
    def get_price_for_product(self, product: Product)-> float:
        """
        Must get a price of a product is USD.
        """
        raise NotImplementedError
