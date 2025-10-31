from django.contrib import admin
from .models import HealthRecord, Vaccination, WeightRecord

@admin.register(HealthRecord)
class HealthRecordAdmin(admin.ModelAdmin):
    list_display = ['livestock', 'record_type', 'date', 'veterinarian', 'cost', 'next_checkup_date']
    list_filter = ['record_type', 'date']
    search_fields = ['livestock__tag_number', 'veterinarian', 'diagnosis']
    readonly_fields = ['created_at', 'updated_at']
    autocomplete_fields = ['livestock']
    fieldsets = (
        ('Basic Information', {
            'fields': ('livestock', 'record_type', 'date', 'veterinarian')
        }),
        ('Medical Details', {
            'fields': ('diagnosis', 'treatment', 'medications', 'cost')
        }),
        ('Follow-up', {
            'fields': ('next_checkup_date', 'notes', 'attachments')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Vaccination)
class VaccinationAdmin(admin.ModelAdmin):
    list_display = ['livestock', 'vaccine_name', 'date_administered', 'next_due_date', 'is_due', 'veterinarian']
    list_filter = ['date_administered', 'next_due_date']
    search_fields = ['livestock__tag_number', 'vaccine_name', 'veterinarian']
    readonly_fields = ['created_at', 'updated_at', 'is_due']
    autocomplete_fields = ['livestock']

@admin.register(WeightRecord)
class WeightRecordAdmin(admin.ModelAdmin):
    list_display = ['livestock', 'date', 'weight', 'created_at']
    list_filter = ['date']
    search_fields = ['livestock__tag_number']
    readonly_fields = ['created_at']
    autocomplete_fields = ['livestock']
