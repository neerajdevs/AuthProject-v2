from django.db import models
from django.conf import settings
from django.db import models
from django.conf import settings


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    # Identity
    username = models.CharField(
        max_length=30,
        unique=True,
        blank=True,
        null=True,
        help_text="Public unique username"
    )

    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)

    # Display
    bio = models.TextField(blank=True)

    profile_image = models.ImageField(
        upload_to="profileImages/",
        blank=True,
        null=True
    )

    # System flags
    is_completed = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def __str__(self):
        return self.username or self.user.email
