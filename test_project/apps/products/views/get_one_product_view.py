from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.response import Response

from apps.prices.services import get_prices_for_product_and_date
from apps.products.models import Product
from apps.products.serializers import ProductDataSerializer


class GetOneProductView(generics.GenericAPIView):
    serializer_class = ProductDataSerializer

    def get(self, request, product_id):
        product = get_object_or_404(Product, pk=product_id)
        product.prices = get_prices_for_product_and_date(product)
        return Response(self.get_serializer(product).data)
