from django import forms
from .models import Attendee


class AttendeeForm(forms.ModelForm):
    class Meta:
        model = Attendee
        fields = [
            "full_name",
            "email",
            "phone",
            "church_or_group",
            "payment_receipt",
        ]

    def clean_payment_receipt(self):
        receipt = self.cleaned_data.get("payment_receipt")

        if not receipt:
            raise forms.ValidationError("Please upload your payment receipt before registering.")

        return receipt