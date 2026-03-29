from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # Actual routes for navbar
    path('product-management/', views.product_management_view, name='product_management'),
    path('product-management/edit/<int:product_id>/', views.edit_product_view, name='edit_product'),
    path('product-management/delete/<int:product_id>/', views.delete_product_view, name='delete_product'),
    
    path('customer-management/', views.customer_management_view, name='customer_management'),
    path('sales-entry/', views.sales_entry_view, name='sales_entry'),
    path('sales-report/', views.sales_report_view, name='sales_report'),
    path('invoice/', views.invoice_view, name='invoice'),
    path('user-management/', views.user_management_view, name='user_management'),
    path('settings/', views.settings_view, name='settings'),
    path('invoice/<int:id>/download/', views.download_invoice, name='download_invoice'),
    path('invoice/<int:id>/print/', views.print_invoice, name='print_invoice'),
    path('invoice/<str:invoice_id>/download/', views.download_invoice, name='download_invoice')

]
