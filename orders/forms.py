from django import forms

from .models import Order, OrderApplication


class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ["service_type", "location", "note", "budget"]
        widgets = {"note": forms.Textarea(attrs={"rows": 3})}


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = OrderApplication
        fields = ["message"]
