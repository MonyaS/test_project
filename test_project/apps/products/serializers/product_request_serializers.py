from rest_framework import serializers

from apps.products.enums import SortFieldEnum, SortOrderEnum


class ProductSortRequestSerializer(serializers.Serializer):
    sort_by = serializers.ChoiceField(
        choices=[(tag.value, tag.name) for tag in SortFieldEnum],
        help_text="Field for sorting 'avg_price' or 'growing_rate'",
        default="avg_price"
    )

    order = serializers.ChoiceField(
        choices=[(tag.value, tag.name) for tag in SortOrderEnum], default="asc"
    )

class ProductHistoryRequestSerializer(serializers.Serializer):
    search_timedelta = serializers.IntegerField(
        min_value=1,
        max_value=30,
        default=30
    )