from rest_framework import serializers

from apps.prices.models import Price
from apps.stores.serializers import StoreSerializer


class PriceInfoSerializer(serializers.ModelSerializer):
    store = StoreSerializer()

    class Meta:
        fields = ["id", "price", "store"]
        model = Price
