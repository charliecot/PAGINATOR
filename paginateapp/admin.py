from django.contrib import admin
from .models import Product
# Register your models here.

#admin.site.register(Product)
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "category", "stock", "created_at")
    list_filter = ("category", "created_at")
    search_fields = ("name", "description")