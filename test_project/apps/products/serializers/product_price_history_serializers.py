from rest_framework import serializers

from apps.prices.serializers import PriceInfoSerializer


class ProductPriceHistorySerializer(serializers.Serializer):
    date = serializers.DateField()
    avg_price = serializers.DecimalField(max_digits=10, decimal_places=2)
    prices = PriceInfoSerializer(many=True)
