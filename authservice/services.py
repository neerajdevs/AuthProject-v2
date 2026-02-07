from .models import User, EmailVerification
from django.core.mail import send_mail
from django.conf import settings

def register_user(email, password):
    user = User.objects.create_user(
        email=email,
        password=password
    )

    verification = EmailVerification.objects.create(user=user)

    verify_url = f"http://127.0.0.1:8000/auth/verify/{verification.token}/"

    send_mail(
        "Verify your email",
        f"Click to verify: {verify_url}",
        settings.DEFAULT_FROM_EMAIL,
        [user.email]
    )

    return user
