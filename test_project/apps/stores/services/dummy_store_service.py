import requests

from apps.products.models import Product
from .abstract_store_service import AbstractStoreService


class DummyStoreService(AbstractStoreService):
    """
    Class that implement https://dummyjson.com api
    """

    # Link to store that must be same as store link in DB
    link = "https://dummyjson.com"

    def get_price_for_product(self, product: Product) -> float |None:
        url = f"{self.link}/products/{product.pk}"
        # Get response from store api
        response = requests.get(url)
        response.raise_for_status()

        # example of data response
        # {
        #   "id": 1,
        #   "title": "Essence Mascara Lash Princess",
        #   "description": ....",
        #   "category": "beauty",
        #   "price": 9.99,
        #   "discountPercentage": 7.17,
        #   "rating": 4.94,
        #   "stock": 5,
        #   "tags": [
        #     "beauty",
        #     "mascara"
        #   ],
        #   "brand": "Essence",
        #   "sku": "RCH45Q1A",
        #   "weight": 2,
        #   "dimensions": {
        #     "width": 23.17,
        #     "height": 14.43,
        #     "depth": 28.01
        #   },
        #   "warrantyInformation": "1 month warranty",
        #   "shippingInformation": "Ships in 1 month",
        #   "availabilityStatus": "Low Stock",
        #   "reviews": [... ],
        #   "returnPolicy": "30 days return policy",
        #   "minimumOrderQuantity": 24,
        #   "meta": {
        #     "createdAt": "2024-05-23T08:56:21.618Z",
        #     "updatedAt": "2024-05-23T08:56:21.618Z",
        #     "barcode": "9164035109868",
        #     "qrCode": "..."
        #   },
        #   "thumbnail": "...",
        #   "images": ["...", "...", "..."]
        # }
        data = response.json()
        price = data.get("price")

        return price
