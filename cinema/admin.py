from django.contrib import admin
from .models import Category, Product, Hall, Ticket, Session


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'slug', 'is_active']
    list_display_links = ['id', 'name']
    search_fields = ['name']
    list_filter = ['is_active']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'price','name','image', 'created','is_active', 'category']
    list_display_links = ['id', 'name']
    search_fields = ['name', 'image', 'slug']
    list_filter = ['is_active', 'category']
    readonly_fields = ['created', 'updated']

@admin.register(Hall)
class HallAdmin(admin.ModelAdmin):
    list_display = ['name','row','seats_in_row']
    list_display_links = ['name']
    search_fields = ['name']

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ['session','row','seat','name']
    list_display_links = ['session','row','seat', 'name']
    search_fields = ['name']

@admin.register(Session)
class SessionAdmin(admin.ModelAdmin):
    list_display = ['name','price','datetime']
    list_display_links = ['name']
    search_fields = ['name']







