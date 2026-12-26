# users/management/commands/fill_payments.py
from django.core.management.base import BaseCommand
from materials.models import Course, Lesson
from users.models import Payment, User


class Command(BaseCommand):
    help = 'Наполняет базу данных тестовыми платежами'

    def handle(self, *args, **options):
        user, _ = User.objects.get_or_create(
            email='student@example.com',
            defaults={'city': 'Москва', 'phone': '+79990001122'},
        )

        course, _ = Course.objects.get_or_create(
            title='Python-разработчик',
            defaults={'description': 'Базовый курс по Python и DRF'},
        )

        lesson, _ = Lesson.objects.get_or_create(
            title='Введение в сериализаторы',
            course=course,
            defaults={'description': 'Урок про ModelSerializer и SerializerMethodField'},
        )

        payments_data = [
            {
                'user': user,
                'paid_course': course,
                'paid_lesson': None,
                'amount': 45000.00,
                'payment_method': Payment.TRANSFER,
            },
            {
                'user': user,
                'paid_course': None,
                'paid_lesson': lesson,
                'amount': 2500.00,
                'payment_method': Payment.CASH,
            },
        ]

        for item in payments_data:
            Payment.objects.create(**item)

        self.stdout.write(self.style.SUCCESS('Тестовые платежи успешно добавлены в базу данных!'))
