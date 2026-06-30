from django.db import models


class Attendee(models.Model):
    PAYMENT_CHOICES = [
        ("Pending", "Pending"),
        ("Paid", "Paid"),
        ("Rejected", "Rejected"),
    ]

    full_name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    church_or_group = models.CharField(max_length=150, blank=True)
    registration_fee = models.PositiveIntegerField(default=2000)
    payment_receipt = models.FileField(upload_to="receipts/", null=True)
    payment_status = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def registration_number(self):
        if self.id:
            return f"CCC-2026-{self.id:04d}"
        return "Pending"

    def __str__(self):
        return self.full_name