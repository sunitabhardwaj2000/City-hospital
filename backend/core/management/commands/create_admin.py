
import os
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        User = get_user_model()

        username = os.getenv("DJANGO_SUPERUSER_USERNAME")
        email = os.getenv("DJANGO_SUPERUSER_EMAIL")
        password = os.getenv("DJANGO_SUPERUSER_PASSWORD")

        if not all([username, email, password]):
            self.stdout.write("Admin variables missing")
            return

        user = User.objects.filter(email=email).first()

        if user:
            user.set_password(password)
            user.is_staff = True
            user.is_superuser = True
            user.role = "admin"
            user.is_approved = True
            user.save()
        else:
            User.objects.create_superuser(
                username=username,
                email=email,
                password=password,
                role="admin",
                is_approved=True
            )

        self.stdout.write("Admin created or updated successfully")
