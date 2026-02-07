from django.contrib import admin
from .models import Person, Product  # ← CAMBIAR Company por Product

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ['name', 'birth', 'slug']
    search_fields = ['name']

@admin.register(Product)  # ← REGISTRAR Product en el admin
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'category', 'user', 'date_published']
    list_filter = ['category', 'date_published']
    search_fields = ['name', 'description']