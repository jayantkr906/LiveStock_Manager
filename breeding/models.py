from django.db import models
from django.core.validators import MinValueValidator
from livestock.models import Livestock

class BreedingRecord(models.Model):
    STATUS_CHOICES = [
        ('planned', 'Planned'),
        ('in_progress', 'In Progress'),
        ('successful', 'Successful'),
        ('failed', 'Failed'),
        ('aborted', 'Aborted'),
    ]

    mother = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='breeding_as_mother'
    )
    father = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='breeding_as_father'
    )
    breeding_date = models.DateField()
    expected_due_date = models.DateField(null=True, blank=True)
    actual_birth_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='planned')
    number_of_offspring = models.PositiveIntegerField(default=0)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-breeding_date']
        verbose_name = 'Breeding Record'
        verbose_name_plural = 'Breeding Records'

    def __str__(self):
        return f"{self.mother.tag_number} x {self.father.tag_number} ({self.breeding_date})"

    @property
    def is_overdue(self):
        from datetime import date
        if self.expected_due_date and not self.actual_birth_date:
            return date.today() > self.expected_due_date
        return False


class Offspring(models.Model):
    breeding_record = models.ForeignKey(
        BreedingRecord,
        on_delete=models.CASCADE,
        related_name='offspring'
    )
    livestock = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='birth_record',
        null=True,
        blank=True
    )
    birth_weight = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Birth weight in kg",
        null=True,
        blank=True
    )
    health_status = models.CharField(
        max_length=50,
        choices=[
            ('healthy', 'Healthy'),
            ('weak', 'Weak'),
            ('stillborn', 'Stillborn'),
            ('deceased', 'Deceased'),
        ],
        default='healthy'
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['breeding_record', 'id']
        verbose_name = 'Offspring'
        verbose_name_plural = 'Offspring'

    def __str__(self):
        if self.livestock:
            return f"Offspring: {self.livestock.tag_number}"
        return f"Offspring of {self.breeding_record}"
