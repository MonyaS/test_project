from datetime import datetime, timedelta
from typing import List

from django.core.management.base import BaseCommand, CommandError
from django.db.transaction import atomic

from apps.currencies.dtos import CurrencyRateDTO
from apps.currencies.models import CurrencyProvider, CurrencyRate
from apps.currencies.provider_services.national_ukr_bank_provider import NationalUkrainianBankProvider


class Command(BaseCommand):
    help = "Get currency rate for today."

    def add_arguments(self, parser):
        parser.add_argument('--start', required=True, help='Start date (dd.mm.yyyy)')
        parser.add_argument('--end', required=True, help='End date (dd.mm.yyyy)')

    @atomic
    def handle(self, *args, **kwargs):
        self.stdout.write("Get currency rate from ukrainian national bank for today...")
        try:
            # Parse the string format
            start_str = kwargs['start']
            end_str = kwargs['end']
            start_date = datetime.strptime(start_str, "%d.%m.%Y").date()
            end_date = datetime.strptime(end_str, "%d.%m.%Y").date()
        except ValueError:
            raise CommandError("Incorrect date format, please use dd.mm.yyyy")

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

        while start_date <= end_date:
            # Get rates from api
            rates: List[CurrencyRateDTO] = NationalUkrainianBankProvider().get_rates(start_date)

            # Create or update rates for certain date
            for rate in rates:
                CurrencyRate.objects.update_or_create(
                    currency_code=rate.currency_code,
                    provider=currency_provider,
                    date=start_date,
                    defaults={'rate': rate.rate}
                )
            start_date += timedelta(days=1)
        self.stdout.write(self.style.SUCCESS("Successfully."))
