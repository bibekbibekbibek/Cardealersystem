from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile, Car, Customer, Staff, Sale, Service


class UserProfileInline(admin.StackedInline):
    model = UserProfile
    can_delete = False


class UserAdmin(BaseUserAdmin):
    inlines = [UserProfileInline]


admin.site.unregister(User)
admin.site.register(User, UserAdmin)


@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['id', 'make', 'model', 'year', 'colour', 'price', 'status', 'purchase_date']
    list_filter = ['status', 'fuel_type', 'transmission', 'make']
    search_fields = ['make', 'model', 'colour']
    list_per_page = 25


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'phone', 'city']
    search_fields = ['first_name', 'last_name', 'email', 'phone']
    list_per_page = 25


@admin.register(Staff)
class StaffAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'job_title', 'email', 'phone']
    search_fields = ['first_name', 'last_name', 'job_title']
    list_per_page = 25


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ['id', 'car', 'customer', 'staff', 'sale_date', 'sale_price', 'payment_method']
    list_filter = ['sale_date', 'payment_method']
    search_fields = ['car__make', 'customer__last_name', 'staff__last_name']
    date_hierarchy = 'sale_date'
    list_per_page = 25


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['id', 'car', 'staff', 'service_date', 'service_type', 'service_cost']
    list_filter = ['service_type', 'service_date']
    search_fields = ['car__make', 'staff__last_name', 'notes']
    date_hierarchy = 'service_date'
    list_per_page = 25
