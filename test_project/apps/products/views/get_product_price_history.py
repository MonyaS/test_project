from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.response import Response

from apps.prices.services.product_price_service import get_history_prices_for_product
from apps.products.models import Product
from apps.products.serializers import ProductPriceHistorySerializer
from apps.products.serializers.product_request_serializers import ProductHistoryRequestSerializer


class GetProductPriceHistory(generics.GenericAPIView):
    serializer_class = ProductPriceHistorySerializer

    def get(self, request, product_id):
        params = ProductHistoryRequestSerializer(data=request.query_params)
        params.is_valid(raise_exception=True)
        product = get_object_or_404(Product, pk=product_id)
        prices = get_history_prices_for_product(product, search_timedelta=params.validated_data["search_timedelta"])
        return Response(self.get_serializer(prices, many=True).data)
