from django.contrib import admin
from .models import Orders, Orderdetails, Users, Products

class OrderDetailsInline(admin.TabularInline):
    model = Orderdetails
    extra = 1

@admin.register(Orders)
class OrdersAdmin(admin.ModelAdmin):
    list_display = ('number', 'date', 'userid')
    inlines = [OrderDetailsInline]

@admin.register(Users)
class UsersAdmin(admin.ModelAdmin):
    list_display = ('ferstname', 'name', 'surname', 'login', 'roleid')

@admin.register(Products)
class ProductsAdmin(admin.ModelAdmin):
    list_display = ('productsid', 'tovarnameid', 'price')

admin.site.site_header = "Чудо Обувь"