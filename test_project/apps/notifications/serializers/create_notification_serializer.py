from rest_framework import serializers


class CreatingNotificationRequestSerializer(serializers.Serializer):
     tracking_price = serializers.DecimalField(max_digits=10, decimal_places=2)