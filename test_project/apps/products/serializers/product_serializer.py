from rest_framework import serializers

from apps.products.models import Product
from apps.stores.serializers import StoreSerializer


class ProductInfoSerializer(serializers.ModelSerializer):
    class Meta:
        fields = ["id", "title"]
        model = Product


class ProductPricesListSerializer(serializers.Serializer):
    store = StoreSerializer()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)


class ProductInfoGrowingRateSerializer(serializers.ModelSerializer):
    growing_rate = serializers.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        fields = ["id", "title", "growing_rate"]
        model = Product


class ProductItemListSerializer(serializers.Serializer):
    product = ProductInfoSerializer()
    prices = ProductPricesListSerializer(many=True)


class ProductsListSerializer(serializers.Serializer):
    products = ProductItemListSerializer(many=True)


class ProductDataSerializer(serializers.ModelSerializer):
    prices = ProductPricesListSerializer(many=True)

    class Meta:
        fields = ["id", "title", "description", "prices"]
        model = Product
