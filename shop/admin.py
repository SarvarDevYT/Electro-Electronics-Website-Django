from django.contrib import admin
from .models import Person, Product

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'email', 'birth_date')
    search_fields = ('name', 'email')

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'new_price', 'old_price', 'badge')
    search_fields = ('name', 'category')
    list_filter = ('badge', 'category')

