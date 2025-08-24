from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from donations.models import Collect, Payment
from faker import Faker
import random
from decimal import Decimal
from django.utils import timezone
from datetime import timedelta

User = get_user_model()
fake = Faker('ru_RU')


class Command(BaseCommand):
    help = 'Fill database with mock data'

    def add_arguments(self, parser):
        parser.add_argument('--users', type=int, default=100)
        parser.add_argument('--collects', type=int, default=50)
        parser.add_argument('--payments', type=int, default=1000)

    def handle(self, *args, **options):
        self.stdout.write('Creating mock data...')

        self.create_users(options['users'])
        self.create_collects(options['collects'])
        self.create_payments(options['payments'])

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created: {User.objects.count()} users, '
                f'{Collect.objects.count()} collects, '
                f'{Payment.objects.count()} payments'
            )
        )

    def create_users(self, count):
        if User.objects.exists():
            users = list(User.objects.all())
            self.stdout.write(f'Using existing {len(users)} users')
            return users

        users = []
        for i in range(count):
            user = User(
                username=fake.unique.user_name(),
                email=fake.unique.email(),
                first_name=fake.first_name(),
                last_name=fake.last_name(),
                is_active=True
            )
            user.set_password('testpass123')
            users.append(user)

        User.objects.bulk_create(users)
        self.stdout.write(f'Created {len(users)} users')
        return users

    def create_collects(self, count):
        users = list(User.objects.all())
        if not users:
            self.stdout.write('No users found. Creating users first...')
            users = self.create_users(10)

        occasions = ['birthday', 'wedding', 'medical', 'charity', 'other']

        collects = []
        for _ in range(count):
            collect = Collect(
                author=random.choice(users),
                title=fake.sentence(nb_words=4),
                occasion=random.choice(occasions),
                description=fake.text(max_nb_chars=200),
                target_amount=Decimal(random.randint(1000, 100000)),
                end_datetime=timezone.now() + timedelta(days=random.randint(1, 365))
            )
            collects.append(collect)

        Collect.objects.bulk_create(collects)
        self.stdout.write(f'Created {len(collects)} collects')

    def create_payments(self, count):
        users = list(User.objects.all())
        collects = list(Collect.objects.all())

        if not collects:
            self.stdout.write('No collects found. Creating collects first...')
            collects = self.create_collects(10)

        payments = []
        for _ in range(count):
            payment = Payment(
                collect=random.choice(collects),
                user=random.choice(users),
                amount=Decimal(random.randint(10, 10000)),
                is_paid=True
            )
            payments.append(payment)

        Payment.objects.bulk_create(payments)

        # Update collect amounts
        for collect in collects:
            total = sum(p.amount for p in payments if p.collect == collect)
            collect.current_amount = total
        Collect.objects.bulk_update(collects, ['current_amount'])

        self.stdout.write(f'Created {len(payments)} payments')