"""
Celery tasks for updating prices every day at 3 a.m.
TODO Implement by starting worker and add redis to environment
"""

from celery import shared_task

from .services import update_prices_for_all_products


@shared_task
def scheduled_update_prices():
    return update_prices_for_all_products()


# settings.py
from celery.schedules import crontab

CELERY_BEAT_SCHEDULE = {
    'update-prices-every-3am': {
        'task': 'apps.prices.tasks.scheduled_update_prices',
        'schedule': crontab(hour=3, minute=0),
    },
}
