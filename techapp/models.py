from django.db import models
from django.core.validators import RegexValidator, EmailValidator


# Mobile number regex (supports Indian 10-digit numbers)
mobile_validator = RegexValidator(
    regex=r'^[6-9]\d{9}$',
    message="Enter a valid 10-digit mobile number starting with 6, 7, 8, or 9."
)


class ContactMessage(models.Model):
    full_name = models.CharField(max_length=150)

    email = models.EmailField(
        validators=[EmailValidator(message="Enter a valid email address.")]
    )

    mobile = models.CharField(
        max_length=10,
        validators=[mobile_validator],
        help_text="10-digit mobile number"
    )

    company = models.CharField(max_length=200, blank=True, null=True)
    message = models.TextField()

    ip_address = models.GenericIPAddressField(blank=True, null=True)
    browser = models.CharField(max_length=50, blank=True)
    operating_system = models.CharField(max_length=50, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.email}"
