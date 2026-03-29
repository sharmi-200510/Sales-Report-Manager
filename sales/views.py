from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Product, Customer, Sale, Invoice, Setting
from .forms import ProductForm, CustomerForm, SaleForm, InvoiceForm, SettingForm, CustomUserCreationForm
from django.db.models import Sum
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from .models import Invoice
from django.db.models import Count


def home(request):
    return render(request, 'home.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'signup.html', {'form': form})

@login_required
def dashboard_view(request):
    total_revenue = Sale.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    new_orders = Sale.objects.count()
    active_customers = Customer.objects.count()
    return render(request, 'dashboard.html', {
        'total_revenue': total_revenue,
        'new_orders': new_orders,
        'active_customers': active_customers,
    })

@login_required
def product_management_view(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_management')
    else:
        form = ProductForm()

    products = Product.objects.all()

    for p in products:
        p.total_customers = Sale.objects.filter(product=p).values('customer').distinct().count()

    return render(request, 'product_management.html', {
        'form': form,
        'products': products
    })
    

@login_required
def edit_product_view(request, product_id):
    product = Product.objects.get(id=product_id)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_management')
    else:
        form = ProductForm(instance=product)
    # We will reuse the same view/template but pass a context flag
    products = Product.objects.all()
    return render(request, 'product_management.html', {
        'form': form, 
        'products': products,
        'editing': True,
        'edit_id': product.id
    })

@login_required
def delete_product_view(request, product_id):
    product = Product.objects.get(id=product_id)
    product.delete()
    return redirect('product_management')

@login_required
def customer_management_view(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('customer_management')
    else:
        form = CustomerForm()
    customers = Customer.objects.all()
    return render(request, 'customer_management.html', {'form': form, 'customers': customers})

@login_required
def sales_entry_view(request):
    if request.method == 'POST':
        form = SaleForm(request.POST)
        if form.is_valid():
            sale = form.save(commit=False)
            sale.total_amount = sale.product.price * sale.quantity
            sale.save()
            # Update customer's total spent
            customer = sale.customer
            customer.total_spent += sale.total_amount
            customer.save()
            return redirect('sales_entry')
    else:
        form = SaleForm()
    return render(request, 'sales_entry.html', {'form': form})

@login_required
def sales_report_view(request):
    sales = Sale.objects.all().order_by('-sale_date')
    total_revenue = sales.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_orders = sales.count()
    avg_order = (total_revenue / total_orders) if total_orders > 0 else 0
    return render(request, 'sales_report.html', {
        'sales': sales,
        'total_revenue': total_revenue,
        'total_orders': total_orders,
        'avg_order': avg_order
    })

@login_required
def invoice_view(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('invoice')
    else:
        form = InvoiceForm()
    invoices = Invoice.objects.all()
    return render(request, 'invoice.html', {'form': form, 'invoices': invoices})

@login_required
def user_management_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            # Create a random placeholder password since admin is creating them
            user.set_password('welcome123') 
            user.save()
            return redirect('user_management')
    else:
        form = CustomUserCreationForm()
    users = User.objects.all()
    return render(request, 'user_management.html', {'form': form, 'users': users})

@login_required
def settings_view(request):
    setting = Setting.objects.first()
    if not setting:
        setting = Setting.objects.create()
        
    if request.method == 'POST':
        form = SettingForm(request.POST, instance=setting)
        if form.is_valid():
            form.save()
            return redirect('settings')
    else:
        form = SettingForm(instance=setting)
    return render(request, 'settings.html', {'form': form})

def logout_view(request):
    auth_logout(request)
    return redirect('home')

def download_invoice(request, id):
    invoice = Invoice.objects.get(pk=id)

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="invoice_{invoice.invoice_id}.pdf"'

    p = canvas.Canvas(response)

    p.drawString(100, 800, f"Invoice ID: {invoice.invoice_id}")
    p.drawString(100, 780, f"Client: {invoice.client.name}")
    p.drawString(100, 760, f"Amount: ₹{invoice.amount}")
    p.drawString(100, 740, f"Status: {invoice.status}")

    p.showPage()
    p.save()

    return response

def print_invoice(request, id):
    invoice = Invoice.objects.get(pk=id)
    return render(request, 'print_invoice.html', {'invoice': invoice})

def invoice_view(request):
    if request.method == 'POST':
        form = InvoiceForm(request.POST)
        if form.is_valid():
            form.save()  
    else:
        form = InvoiceForm()

    invoices = Invoice.objects.all()

    return render(request, 'invoice.html', {
        'form': form,
        'invoices': invoices
    })