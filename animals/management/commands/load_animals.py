import csv
from django.core.management.base import BaseCommand
from animals.models import Animal
from django.utils.dateparse import parse_date


class Command(BaseCommand):
    help = 'Load animals from CSV file'

    def add_arguments(self, parser):
        parser.add_argument('csv_file', type=str)

    def handle(self, *args, **kwargs):
        file_path = kwargs['csv_file']

        with open(file_path, newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            count = 0
            for row in reader:
                Animal.objects.create(
                    name=row['name'],
                    age=int(row['age']),
                    weight=float(row['weight']),
                    born_in_captivity=row['born_in_captivity'] in ['True', 'true', '1'],
                    date_added=parse_date(row['date_added'])
                )
                count += 1

        self.stdout.write(self.style.SUCCESS(f'{count} animals loaded successfully!'))