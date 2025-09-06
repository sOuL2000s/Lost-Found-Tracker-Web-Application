# items/admin.py

from django.contrib import admin
from .models import LostFoundItem

@admin.register(LostFoundItem)
class LostFoundItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'item_type', 'category', 'date_lost_found', 'contact_email', 'is_resolved', 'timestamp', 'poster')
    list_filter = ('item_type', 'category', 'is_resolved', 'date_lost_found')
    search_fields = ('title', 'description', 'location_description', 'contact_email', 'contact_phone', 'contact_description')
    date_hierarchy = 'timestamp'
    ordering = ('-timestamp',)
    fieldsets = (
        (None, {
            'fields': ('item_type', 'title', 'description', 'category', 'image', 'is_resolved')
        }),
        ('Location & Date', {
            'fields': ('location_description', 'date_lost_found')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'contact_phone', 'contact_description', 'poster')
        }),
    )