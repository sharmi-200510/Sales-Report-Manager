from django.db import models
from django.contrib.auth.models import User
import uuid

class Product(models.Model):
    product_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)

    def __str__(self):
        return self.name

class Customer(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('NEW', 'New'),
        ('INACTIVE', 'Inactive')
    ]
    customer_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    total_spent = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NEW')

    def __str__(self):
        return self.name

class Sale(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='sales')
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='sales')
    quantity = models.IntegerField(default=1)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    sale_date = models.DateField()
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=50, default='Completed')

    def __str__(self):
        return f"Sale {self.id} - {self.product.name}"

class Invoice(models.Model):
    STATUS_CHOICES = [
        ('PAID', 'Paid'),
        ('UNPAID', 'Unpaid'),
        ('OVERDUE', 'Overdue')
    ]
    invoice_id = models.CharField(max_length=50, unique=True)
    client = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='invoices')
    issue_date = models.DateField()
    due_date = models.DateField()
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='UNPAID')

    def __str__(self):
        return self.invoice_id

class Setting(models.Model):
    company_name = models.CharField(max_length=200, default='Sales Pulse, LLC')
    support_email = models.EmailField(default='support@salespulse.com')
    office_address = models.CharField(max_length=500, default='123 Tech Boulevard, Innovation City')
    currency = models.CharField(max_length=50, default='INR (₹)')
    timezone = models.CharField(max_length=100, default='UTC (Coordinated Universal Time)')

    def __str__(self):
        return self.company_name
