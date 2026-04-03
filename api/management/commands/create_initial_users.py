from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from api.models import UserProfile


class Command(BaseCommand):
    help = 'Create initial users for testing'

    def handle(self, *args, **options):
        users_data = [
            {
                'email': 'admin@ambassade.gw',
                'password': 'admin',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': 'admin',
            },
            {
                'email': 'agent@ambassade.gw',
                'password': 'agent',
                'first_name': 'Agent',
                'last_name': 'User',
                'role': 'agent',
            },
            {
                'email': 'citoyen@test.fr',
                'password': 'citoyen',
                'first_name': 'Test',
                'last_name': 'Citizen',
                'role': 'citizen',
            },
        ]

        for user_data in users_data:
            email = user_data['email']
            if not User.objects.filter(username=email).exists():
                user = User.objects.create_user(
                    username=email,
                    email=email,
                    password=user_data['password'],
                    first_name=user_data['first_name'],
                    last_name=user_data['last_name'],
                    is_staff=user_data['role'] == 'admin',
                )
                user.profile.role = user_data['role']
                user.profile.save()
                self.stdout.write(self.style.SUCCESS(f'Created user: {email}'))
            else:
                self.stdout.write(self.style.WARNING(f'User already exists: {email}'))
