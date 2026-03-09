from django.urls import path

from apps.products.views import (
    GetProductsListView,
    GetOneProductView,
    GetProductPriceHistory,
)

# Create your views here.
urlpatterns = [
    # Auth tokens urls
    path(
        "product_list",
        GetProductsListView.as_view(),
        name="product_list",
    ),
    path(
        "product_info/<int:product_id>",
        GetOneProductView.as_view(),
        name="get_one_journal",
    ),
    path(
        "product_price_history/<int:product_id>",
        GetProductPriceHistory.as_view(),
        name="get_one_journal",
    ),
]
