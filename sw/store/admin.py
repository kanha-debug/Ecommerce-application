from django.contrib import admin
from .models import Category, Product, Review, Coupon, Wishlist

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name','slug','is_featured','order']
    list_editable = ['is_featured','order']
    prepopulated_fields = {'slug':('name',)}

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name','category','price','stock','is_active','is_featured','is_new']
    list_editable = ['price','stock','is_active','is_featured','is_new']
    list_filter = ['is_active','is_featured','is_new','category']
    search_fields = ['name','sku']
    prepopulated_fields = {'slug':('name',)}
    readonly_fields = ['sku','created_at','updated_at']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product','user','rating','approved','created_at']
    list_editable = ['approved']

@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ['code','discount_type','value','used_count','is_active','valid_until']
    list_editable = ['is_active']
