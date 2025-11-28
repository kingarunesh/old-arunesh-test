from django.contrib import admin

from techapp.models import ContactMessage


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "email",
        "mobile",
        "company",
        "ip_address",
        "browser",
        "operating_system",
        "created_at",
    )

    search_fields = (
        "full_name",
        "email",
        "mobile",
        "company",
        "ip_address",
        "browser",
        "operating_system",
    )

    list_filter = (
        "browser",
        "operating_system",
        "created_at",
    )

    readonly_fields = (
        "ip_address",
        "browser",
        "operating_system",
        "created_at",
    )

    ordering = ("-created_at",)
