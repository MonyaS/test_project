from abc import ABC

import requests

from apps.products.models import Product


class FakeStoreService(ABC):
    """
    Class that implement https://fakestoreapi.com api
    """
    # Link to store that must be same as store link in DB
    link = "https://fakestoreapi.com"

    def get_price_for_product(self, product: Product) -> float | None:
        url = f"{self.link}/products/{product.pk}"
        # Get response from store api
        response = requests.get(url)
        response.raise_for_status()

        # example of data response
        # {
        #
        #     "id": 0,
        #     "title": "string",
        #     "price": 0.1,
        #     "description": "string",
        #     "category": "string",
        #     "image": "http://example.com"
        #
        # }
        data = response.json()
        price = data.get("price")

        return price
