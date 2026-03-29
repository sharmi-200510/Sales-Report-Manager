from django import forms
from .models import Product, Customer, Sale, Invoice, Setting
from django.contrib.auth.models import User

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['product_id', 'name', 'category', 'price', 'stock']

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['customer_id', 'name', 'email', 'status']

class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = ['customer', 'product', 'quantity', 'sale_date', 'notes']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['sale_date'].widget = forms.DateInput(attrs={'type': 'date'})

class InvoiceForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = ['invoice_id', 'client', 'issue_date', 'due_date', 'amount', 'status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['issue_date'].widget = forms.DateInput(attrs={'type': 'date'})
        self.fields['due_date'].widget = forms.DateInput(attrs={'type': 'date'})

class SettingForm(forms.ModelForm):
    class Meta:
        model = Setting
        fields = ['company_name', 'support_email', 'office_address', 'currency', 'timezone']

class CustomUserCreationForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'is_staff', 'is_superuser']
        labels = {
            'is_staff': 'Manager Access',
            'is_superuser': 'Administrator Access'
        }
        help_texts = {
            'username': '',
            'is_staff': '',
            'is_superuser': '',
        }
