from django.db import models
from django.conf import settings
from django.utils import timezone
from django.core.validators import RegexValidator, EmailValidator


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

    # System fields (auto-filled)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    browser = models.CharField(max_length=50, blank=True)
    operating_system = models.CharField(max_length=50, blank=True)

    # Basic flags
    is_reviewed = models.BooleanField(default=False)                 # Admin reviewed
    contact_with_customer = models.BooleanField(default=False) # Admin contacted

    # CRM fields
    LEAD_STATUS = [
        ("new", "New"),
        ("reviewed", "Reviewed"),
        ("contacted", "Contacted"),
        ("interested", "Interested"),
        ("not_interested", "Not Interested"),
        ("closed", "Closed"),
    ]

    lead_status = models.CharField(
        max_length=20,
        choices=LEAD_STATUS,
        default="new"
    )

    team_notes = models.TextField(blank=True, null=True)
    is_interested = models.BooleanField(default=False)
    contacted_at = models.DateTimeField(blank=True, null=True)

    # 🔗 Assigned to a real Django user
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_contacts",
    )

    created_at = models.DateTimeField(auto_now_add=True)

    # ⭐⭐⭐ AUTO UPDATE LOGIC HERE ⭐⭐⭐
    def save(self, *args, **kwargs):
        # If marked contacted AND timestamp is empty → set time
        if self.contact_with_customer and self.contacted_at is None:
            self.contacted_at = timezone.now()

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.full_name} - {self.email}"
