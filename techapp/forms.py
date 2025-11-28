from django import forms
from techapp.models import ContactMessage


class ContactMessageForm(forms.ModelForm):
    class Meta:
        model = ContactMessage

        # Fields that user will fill
        fields = [
            "full_name",
            "email",
            "mobile",
            "company",
            "message",
        ]

        # Optional: nicer labels
        labels = {
            "full_name": "Full Name",
            "email": "Email Address",
            "mobile": "Mobile Number",
            "company": "Company / Organization (optional)",
            "message": "Message",
        }

        # Optional: custom widgets for better UI
        widgets = {
            "full_name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your full name",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Enter your email address",
            }),
            "mobile": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "10-digit mobile number",
            }),
            "company": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Company / Organization (optional)",
            }),
            "message": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Write your message here...",
            }),
        }
