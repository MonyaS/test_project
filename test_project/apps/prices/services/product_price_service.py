import logging
from collections import defaultdict
from datetime import datetime, date, timedelta
from typing import List

from django.utils import timezone

from apps.prices.models import Price
from apps.products.models import Product
from apps.stores.models import Store
from apps.stores.services import SERVICE_MAP, AbstractStoreService

logger = logging.getLogger(__name__)


def get_prices_for_product_and_date(product: Product, target_date: List[date, datetime, None] = None) -> List[Price]:
    """
    Get all prices for a product for a given date.
    """
    if target_date is None:
        target_date = timezone.now().date()
    if isinstance(target_date, datetime):
        target_date = target_date.date()

    product_prices = []

    stores = Store.objects.all()

    # Iterate over all stores
    for store in stores:
        price_obj = Price.objects.filter(store=store, product=product, created_at=target_date)
        # If price from store already exist add it to list
        if price_obj:
            product_prices.append(price_obj.first())
            continue

    return product_prices


def get_history_prices_for_product(product: Product, search_timedelta: int = 30) -> list:
    """
    Get prices grouped by date for the past search_timedelta days.
    """
    target_date = timezone.now().date() - timedelta(days=search_timedelta)

    prices = Price.objects.filter(
        product=product,
        created_at__gte=target_date
    ).order_by('created_at')

    history_map = defaultdict(list)
    for price in prices:
        history_map[price.created_at].append(price)

    results = []
    for date, price_list in history_map.items():
        # Access the field containing the price value (e.g., 'amount')
        total = sum(p.price for p in price_list)
        avg_price = total / len(price_list) if price_list else 0

        results.append({
            "date": date.date(),
            "avg_price": round(avg_price, 2),
            "prices": price_list
        })

    return results


def update_prices_for_product(product: Product) -> bool:
    """
    Update all prices for a product in all available shops for a given date.
    """
    target_date = timezone.now().date()
    stores = Store.objects.all()

    # Iterate over all stores
    for store in stores:
        price_obj = Price.objects.filter(store=store, product=product, created_at=target_date)
        # If price from store already exist add it to list
        if price_obj:
            continue
        # Get a new price from store API
        store_service: AbstractStoreService = SERVICE_MAP.get(store.link)
        if not store_service:
            logger.error(f"Service with {store} doesn't exist")
            continue

        product_price = store_service().get_price_for_product(product)
        if not product_price:
            logger.debug(f"Product {product} not available in {store}")
            continue

        # Create a new price obj
        Price.objects.create(store=store, product=product, price=product_price)

    return True


def update_prices_for_all_products() -> bool:
    """
    Update all the prices by current date for all available shops.
    """

    products = Product.objects.all()
    # Iterate over all products
    for product in products:
        update_prices_for_product(product)
    return True
