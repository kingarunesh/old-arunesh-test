from django.contrib import admin
from techapp.models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "email",
        "mobile",
        "lead_status",
        "assigned_to",
        "is_interested",
        "contact_with_customer",
        "is_reviewed",
        "created_at",
    )

    list_filter = (
        "lead_status",
        "assigned_to",
        "is_interested",
        "contact_with_customer",
    )

    search_fields = (
        "full_name",
        "email",
        "mobile",
        "company",
    )

    readonly_fields = (
        "created_at",
        "ip_address",
        "browser",
        "operating_system",
    )
