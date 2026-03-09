from datetime import timedelta, datetime, time

from django.db.models import Avg, OuterRef, Subquery, Value, F, DecimalField, Case, When
from django.db.models.functions import Coalesce
from django.utils import timezone

from apps.prices.models import Price


def annotate_growing_rate_service(products):
    """
    Add an annotation to the query set to add the growing_rate value,
    which reflects the current rate of price growth relative to the average price over the last 30 days.
    """
    today = timezone.now().date()
    yesterday = today - timedelta(days=1)
    thirty_days_ago = today - timedelta(days=31)

    # Define start and end of today for index-friendly range lookup
    today_start = timezone.make_aware(datetime.combine(today, time.min))
    today_end = timezone.make_aware(datetime.combine(today, time.max))

    # Define the output field here so it is available for all annotations
    price_field = DecimalField(max_digits=10, decimal_places=2)

    # Average for the 30-day window
    avg_price_subquery = Price.objects.filter(
        product=OuterRef('pk'),
        created_at__range=(thirty_days_ago, yesterday)
    ).values('product').annotate(avg=Avg('price')).values('avg')

    # Average for today using range
    today_price_subquery = Price.objects.filter(
        product=OuterRef('pk'),
        created_at__range=(today_start, today_end)
    ).values('product').annotate(avg=Avg('price')).values('avg')

    return products.annotate(
        avg_price=Coalesce(Subquery(today_price_subquery), Value(0), output_field=price_field),
        historical_avg=Coalesce(Subquery(avg_price_subquery), Value(0), output_field=price_field)
    ).annotate(
        growing_rate=Case(
            When(historical_avg__gt=0, then=F('avg_price') / F('historical_avg')),
            default=Value(0),
            output_field=price_field
        )
    )
