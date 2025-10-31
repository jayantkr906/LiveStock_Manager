from django.contrib import admin
from .models import Livestock, OwnershipRecord, FeedSchedule

@admin.register(Livestock)
class LivestockAdmin(admin.ModelAdmin):
    list_display = ['tag_number', 'name', 'animal_type', 'breed', 'gender', 'current_owner', 'status', 'age_display', 'created_at']
    list_filter = ['animal_type', 'gender', 'status', 'breed', 'created_at']
    search_fields = ['tag_number', 'name', 'breed']
    readonly_fields = ['created_at', 'updated_at', 'age_display', 'age_in_days']
    autocomplete_fields = ['current_owner', 'location', 'mother', 'father']
    fieldsets = (
        ('Identification', {
            'fields': ('tag_number', 'name', 'animal_type', 'breed')
        }),
        ('Physical Attributes', {
            'fields': ('gender', 'date_of_birth', 'age_display', 'color', 'weight', 'photo')
        }),
        ('Ownership & Location', {
            'fields': ('current_owner', 'location', 'status')
        }),
        ('Purchase Information', {
            'fields': ('purchase_date', 'purchase_price'),
            'classes': ('collapse',)
        }),
        ('Lineage', {
            'fields': ('mother', 'father'),
            'classes': ('collapse',)
        }),
        ('Additional Information', {
            'fields': ('notes',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(OwnershipRecord)
class OwnershipRecordAdmin(admin.ModelAdmin):
    list_display = ['livestock', 'owner', 'start_date', 'end_date', 'transfer_reason', 'transfer_price']
    list_filter = ['transfer_reason', 'start_date']
    search_fields = ['livestock__tag_number', 'owner__first_name', 'owner__last_name']
    readonly_fields = ['created_at', 'updated_at']
    autocomplete_fields = ['livestock', 'owner']

@admin.register(FeedSchedule)
class FeedScheduleAdmin(admin.ModelAdmin):
    list_display = ['livestock', 'feed_type', 'quantity', 'frequency', 'start_date', 'is_active']
    list_filter = ['frequency', 'is_active', 'start_date']
    search_fields = ['livestock__tag_number', 'feed_type']
    readonly_fields = ['created_at', 'updated_at']
    autocomplete_fields = ['livestock']
