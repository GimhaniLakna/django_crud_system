from django import forms
from .models import Product

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'quantity']
        labels = {
            'name': 'name',
            'description': 'description',
            'price': 'price',
            'quantity': 'quantity',
        }
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }