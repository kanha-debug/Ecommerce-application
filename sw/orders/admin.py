from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    readonly_fields = ['line_total']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number','full_name','email','status','total','is_paid','created_at']
    list_filter = ['status','is_paid']
    search_fields = ['order_number','email','full_name']
    list_editable = ['status']
    inlines = [OrderItemInline]
    readonly_fields = ['order_number','created_at','updated_at']
