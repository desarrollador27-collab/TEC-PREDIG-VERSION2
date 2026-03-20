from django.contrib.auth.models import User
from django.core.management.base import BaseCommand

from tastypie.models import ApiKey


class Command(BaseCommand):
    help = "Bootstrap minimo del dashboard para entorno local"

    def add_arguments(self, parser):
        parser.add_argument("--username", required=True)
        parser.add_argument("--password", required=True)
        parser.add_argument("--email", required=True)
        parser.add_argument("--org-name", required=False)
        parser.add_argument("--org-id", required=False)
        parser.add_argument("--api-key", required=False)
        parser.add_argument("--ss-url", required=False)
        parser.add_argument("--ss-user", required=False)
        parser.add_argument("--ss-api-key", required=False)
        parser.add_argument("--site-url", required=False)

    def handle(self, *args, **options):
        username = options["username"]
        password = options["password"]
        email = options["email"]
        requested_api_key = options.get("api_key")

        user, _ = User.objects.get_or_create(
            username=username,
            defaults={"email": email, "is_staff": True, "is_superuser": True},
        )
        user.email = email
        user.is_staff = True
        user.is_superuser = True
        user.set_password(password)
        user.save()

        api_key, _ = ApiKey.objects.get_or_create(user=user)
        if requested_api_key:
            api_key.key = requested_api_key
        else:
            api_key.key = api_key.generate_key()
        api_key.save()

        self.stdout.write(self.style.SUCCESS("Dashboard install command completed."))
