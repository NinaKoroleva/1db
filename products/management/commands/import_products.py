import csv
from django.core.management.base import BaseCommand
from products.models import Product

class Command(BaseCommand):
    help = "Импорт товаров из CSV-файла"

    def add_arguments(self, parser):
        parser.add_argument("file_path", type=str, help="Путь к CSV-файлу")

    def handle(self, *args, **options):
        file_path = options["file_path"]
        with open(file_path, newline="", encoding="utf-8") as csvfile:
            reader = csv.DictReader(csvfile)
            products = [
                Product(
                    name=row["name"],
                    description=row.get("description", ""),
                    price=row["price"],
                    quantity=row["quantity"],
                )
                for row in reader
            ]
            Product.objects.bulk_create(products, ignore_conflicts=True)
        self.stdout.write(self.style.SUCCESS("✅ Товары успешно импортированы"))
