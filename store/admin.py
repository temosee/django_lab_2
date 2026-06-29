from django.contrib import admin

from .models import Cart, Customer, Product


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'created_at')
    search_fields = ('name', 'email', 'phone')
    ordering = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'in_stock')
    list_filter = ('in_stock',)
    search_fields = ('name',)
    list_editable = ('price', 'in_stock')
    ordering = ('name',)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('id', 'customer', 'status', 'product_count', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('customer__name', 'customer__email')
    filter_horizontal = ('products',)
    date_hierarchy = 'created_at'

    @admin.display(description='Товаров')
    def product_count(self, obj):
        return obj.product_count()
