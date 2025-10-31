from django.db import models
from django.core.validators import MinValueValidator
from livestock.models import Livestock

class HealthRecord(models.Model):
    RECORD_TYPES = [
        ('checkup', 'Regular Checkup'),
        ('vaccination', 'Vaccination'),
        ('treatment', 'Treatment'),
        ('injury', 'Injury'),
        ('illness', 'Illness'),
        ('surgery', 'Surgery'),
        ('other', 'Other'),
    ]

    livestock = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='health_records'
    )
    record_type = models.CharField(max_length=50, choices=RECORD_TYPES)
    date = models.DateField()
    veterinarian = models.CharField(max_length=200, blank=True)
    diagnosis = models.TextField(blank=True)
    treatment = models.TextField(blank=True)
    medications = models.TextField(blank=True, help_text="List medications prescribed")
    cost = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        null=True,
        blank=True
    )
    next_checkup_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    attachments = models.FileField(upload_to='health_records/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']
        verbose_name = 'Health Record'
        verbose_name_plural = 'Health Records'

    def __str__(self):
        return f"{self.livestock.tag_number} - {self.get_record_type_display()} ({self.date})"


class Vaccination(models.Model):
    livestock = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='vaccinations'
    )
    vaccine_name = models.CharField(max_length=200)
    date_administered = models.DateField()
    next_due_date = models.DateField(null=True, blank=True)
    batch_number = models.CharField(max_length=100, blank=True)
    veterinarian = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date_administered']
        verbose_name = 'Vaccination'
        verbose_name_plural = 'Vaccinations'

    def __str__(self):
        return f"{self.livestock.tag_number} - {self.vaccine_name} ({self.date_administered})"

    @property
    def is_due(self):
        from datetime import date
        if self.next_due_date:
            return date.today() >= self.next_due_date
        return False


class WeightRecord(models.Model):
    livestock = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='weight_records'
    )
    date = models.DateField()
    weight = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Weight in kg"
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']
        verbose_name = 'Weight Record'
        verbose_name_plural = 'Weight Records'

    def __str__(self):
        return f"{self.livestock.tag_number} - {self.weight}kg ({self.date})"
