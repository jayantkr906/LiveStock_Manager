from django.contrib import admin
from .models import Owner, Location

@admin.register(Owner)
class OwnerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone', 'city', 'state', 'livestock_count', 'is_active', 'created_at']
    list_filter = ['is_active', 'state', 'country', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'phone', 'city']
    autocomplete_fields = []
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Address', {
            'fields': ('address', 'city', 'state', 'zip_code', 'country')
        }),
        ('Additional Information', {
            'fields': ('notes', 'is_active')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'location_type', 'capacity', 'current_occupancy', 'occupancy_percentage', 'is_active']
    list_filter = ['location_type', 'is_active']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at', 'current_occupancy', 'occupancy_percentage']
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'location_type', 'capacity', 'description')
        }),
        ('Location Details', {
            'fields': ('address', 'is_active')
        }),
        ('Statistics', {
            'fields': ('current_occupancy', 'occupancy_percentage'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
