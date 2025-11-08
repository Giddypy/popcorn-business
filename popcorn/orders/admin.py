from django.contrib import admin
from .models import Branch, Order

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'phone', 'email')
    search_fields = ('name', 'address')

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'branch', 'customer_name', 'phone_number', 'popcorn_type', 'quantity', 'price_total', 'status', 'created_at')
    list_filter = ('branch', 'status', 'created_at')
    search_fields = ('customer_name', 'phone_number', 'shipping_address')
    readonly_fields = ('created_at',)
