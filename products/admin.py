from django.contrib import admin
from .models import Product, ProductImage, Brand

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 3   # number of empty image fields

class ProductAdmin(admin.ModelAdmin):
    inlines = [ProductImageInline]

admin.site.register(Product, ProductAdmin)
admin.site.register(Brand)