from django.contrib import admin
from django.utils.html import format_html
from .models import Attendee


@admin.register(Attendee)
class AttendeeAdmin(admin.ModelAdmin):
    list_display = (
        "registration_number",
        "full_name",
        "email",
        "phone",
        "registration_fee",
        "payment_status",
        "receipt_link",
        "created_at",
    )
    list_editable = ("payment_status",)
    search_fields = ("full_name", "email", "phone")
    list_filter = ("payment_status", "created_at")
    readonly_fields = ("registration_number", "receipt_link", "created_at")
    ordering = ("-created_at",)

    def receipt_link(self, obj):
        if obj.payment_receipt:
            return format_html(
                '<a href="{}" target="_blank">View Receipt</a>',
                obj.payment_receipt.url,
            )
        return "No receipt"

    receipt_link.short_description = "Receipt"