from django import forms
from django.utils import timezone

from .models import QuoteRequest


class QuoteRequestForm(forms.ModelForm):
    class Meta:
        model = QuoteRequest
        fields = ["name", "phone", "email", "service", "needed_by", "details"]
        labels = {
            "name": "Your name",
            "email": "Email (optional)",
            "service": "What do you need?",
            "details": "Tell us about it",
            "needed_by": "Needed by (optional)",
        }
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "phone": forms.TextInput(attrs={"autocomplete": "tel", "inputmode": "tel"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "details": forms.Textarea(attrs={
                "rows": 5,
                "placeholder": "Size, quantity, colours, event date or anything else we should know",
            }),
            "needed_by": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["service"].choices = [("", "Choose a service")] + list(
            self.fields["service"].choices
        )[1:]

    def clean_phone(self):
        phone = self.cleaned_data["phone"].strip()
        digits = [ch for ch in phone if ch.isdigit()]
        if len(digits) < 9:
            raise forms.ValidationError("Enter a phone number with at least 9 digits.")
        return phone

    def clean_needed_by(self):
        needed_by = self.cleaned_data.get("needed_by")
        if needed_by and needed_by < timezone.localdate():
            raise forms.ValidationError("Choose today or a later date.")
        return needed_by
