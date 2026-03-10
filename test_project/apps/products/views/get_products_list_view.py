from django.db.models import Prefetch
from rest_framework import generics
from rest_framework.response import Response

from apps.prices.models import Price
from apps.prices.services import get_prices_for_product_and_date, update_prices_for_all_products
from apps.prices.services.annotate_growing_rate_service import annotate_growing_rate_service
from apps.products.serializers import (
    ProductsListSerializer,
    ProductSortRequestSerializer,
)


class GetProductsListView(generics.GenericAPIView):
    serializer_class = ProductsListSerializer

    def get(self, request):
        params = ProductSortRequestSerializer(data=request.query_params)
        params.is_valid(raise_exception=True)

        queryset = request.user.products.prefetch_related(
            Prefetch('product_prices', queryset=Price.objects.order_by('-created_at'))
        )

        update_prices_for_all_products()
        queryset = annotate_growing_rate_service(queryset)

        sort_field = params.validated_data["sort_by"]
        if sort_field not in ['avg_price', 'growing_rate']:
            sort_field = 'id'

        if params.validated_data["order"] == "desc":
            sort_field = f'-{sort_field}'

        products = queryset.order_by(sort_field)

        data = {"products": []}

        for product in products:
            product_item = {
                "product": product,
                "prices": get_prices_for_product_and_date(product),
            }
            data["products"].append(product_item)
        return Response(self.get_serializer(data).data)
