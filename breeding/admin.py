from django.contrib import admin
from .models import BreedingRecord, Offspring

class OffspringInline(admin.TabularInline):
    model = Offspring
    extra = 1
    autocomplete_fields = ['livestock']

@admin.register(BreedingRecord)
class BreedingRecordAdmin(admin.ModelAdmin):
    list_display = ['mother', 'father', 'breeding_date', 'expected_due_date', 'actual_birth_date', 'status', 'number_of_offspring', 'is_overdue']
    list_filter = ['status', 'breeding_date']
    search_fields = ['mother__tag_number', 'father__tag_number']
    readonly_fields = ['created_at', 'updated_at', 'is_overdue']
    autocomplete_fields = ['mother', 'father']
    inlines = [OffspringInline]
    fieldsets = (
        ('Parents', {
            'fields': ('mother', 'father')
        }),
        ('Breeding Information', {
            'fields': ('breeding_date', 'expected_due_date', 'actual_birth_date', 'status')
        }),
        ('Results', {
            'fields': ('number_of_offspring', 'notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at', 'is_overdue'),
            'classes': ('collapse',)
        }),
    )

@admin.register(Offspring)
class OffspringAdmin(admin.ModelAdmin):
    list_display = ['breeding_record', 'livestock', 'birth_weight', 'health_status', 'created_at']
    list_filter = ['health_status', 'created_at']
    search_fields = ['livestock__tag_number', 'breeding_record__mother__tag_number']
    readonly_fields = ['created_at']
    autocomplete_fields = ['breeding_record', 'livestock']
