from django.core.management.base import BaseCommand
from vehicle.models import Car, Mileage
from users.models import User


class Command(BaseCommand):
    help = 'Создает 100 машин с пробегом'

    def handle(self, *args, **options):
        self.stdout.write('Начинаем создавать данные...')

        # 1. Берем первого пользователя (или создаем)
        user, created = User.objects.get_or_create(
            username='admin',
            defaults={'email': 'admin@admin.ru', 'password': 'admin123'}
        )

        # 2. Создаем 100 машин
        for i in range(1, 101):
            car = Car.objects.create(
                title=f'Машина {i}',
                description=f'Описание машины {i}',
                owner=user
            )

            # 3. Для каждой машины создаем 5 записей пробега (по годам)
            years = [2020, 2021, 2022, 2023, 2024]
            for year in years:
                mileage = i * 1000 + year * 100  # просто формула, не рандом
                Mileage.objects.create(
                    car=car,
                    mileage=mileage,
                    year=year
                )

            if i % 20 == 0:
                self.stdout.write(f'Создано {i} машин...')

        self.stdout.write(self.style.SUCCESS('Готово! Создано 100 машин, у каждой по 5 записей пробега'))