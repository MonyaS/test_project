from django.utils import timezone
from typing import List

from django.core.management.base import BaseCommand
from django.db.transaction import atomic

from apps.currencies.dtos import CurrencyRateDTO
from apps.currencies.models import CurrencyProvider, CurrencyRate
from apps.currencies.provider_services.national_ukr_bank_provider import NationalUkrainianBankProvider


class Command(BaseCommand):
    help = "Get currency rate for today."

    @atomic
    def handle(self, *args, **kwargs):
        self.stdout.write("Get currency rate from ukrainian national bank for today...")

        today = timezone.now().date()

        # Get rates from api
        rates: List[CurrencyRateDTO] = NationalUkrainianBankProvider().get_rates()

        # Get or create provider
        currency_provider = CurrencyProvider.objects.filter(
            link="https://bank.gov.ua/"
        ).first()
        if not currency_provider:
            currency_provider = CurrencyProvider.objects.create(
                title="Національний Банк України",
                description="Національний Банк України",
                link="https://bank.gov.ua/"
            )

        # Create or update rates for certain date
        for rate in rates:
            CurrencyRate.objects.update_or_create(
                currency_code=rate.currency_code,
                provider=currency_provider,
                date=today,
                defaults={'rate': rate.rate}
            )
        self.stdout.write(self.style.SUCCESS("Successfully."))
