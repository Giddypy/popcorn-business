from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['branch', 'customer_name', 'phone_number', 'shipping_address', 'popcorn_type', 'quantity', 'price_total', 'note']
        widgets = {
            'branch': forms.HiddenInput(),
            'note': forms.Textarea(attrs={'rows':2}),
        }
