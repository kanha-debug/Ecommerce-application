from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as Base
from .models import User, Address

@admin.register(User)
class UserAdmin(Base):
    list_display = ['email','first_name','last_name','is_staff','date_joined']
    ordering = ['-date_joined']
    search_fields = ['email','first_name','last_name']
    fieldsets = (
        (None, {'fields': ('email','password')}),
        ('Info', {'fields': ('first_name','last_name','phone')}),
        ('Permissions', {'fields': ('is_active','is_staff','is_superuser')}),
    )
    add_fieldsets = ((None, {'fields': ('email','first_name','last_name','password1','password2')}),)

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['user','full_name','city','country','is_default']
