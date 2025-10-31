from django.db import models
from django.core.validators import MinValueValidator
from owners.models import Owner, Location

class Livestock(models.Model):
    ANIMAL_TYPES = [
        ('cattle', 'Cattle'),
        ('sheep', 'Sheep'),
        ('goat', 'Goat'),
        ('pig', 'Pig'),
        ('horse', 'Horse'),
        ('chicken', 'Chicken'),
        ('duck', 'Duck'),
        ('turkey', 'Turkey'),
        ('other', 'Other'),
    ]

    GENDER_CHOICES = [
        ('male', 'Male'),
        ('female', 'Female'),
    ]

    STATUS_CHOICES = [
        ('alive', 'Alive'),
        ('sold', 'Sold'),
        ('deceased', 'Deceased'),
        ('transferred', 'Transferred'),
    ]

    tag_number = models.CharField(max_length=50, unique=True, help_text="Unique identification tag")
    name = models.CharField(max_length=200, blank=True)
    animal_type = models.CharField(max_length=50, choices=ANIMAL_TYPES)
    breed = models.CharField(max_length=100, blank=True)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    color = models.CharField(max_length=100, blank=True)
    weight = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Weight in kg",
        null=True,
        blank=True
    )
    
    current_owner = models.ForeignKey(
        Owner,
        on_delete=models.PROTECT,
        related_name='livestock_owned'
    )
    location = models.ForeignKey(
        Location,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='livestock_located'
    )
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='alive')
    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        null=True,
        blank=True
    )
    purchase_date = models.DateField(null=True, blank=True)
    
    mother = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='offspring_as_mother'
    )
    father = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='offspring_as_father'
    )
    
    photo = models.ImageField(upload_to='livestock_photos/', blank=True, null=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Livestock'
        verbose_name_plural = 'Livestock'

    def __str__(self):
        if self.name:
            return f"{self.tag_number} - {self.name}"
        return f"{self.tag_number} ({self.get_animal_type_display()})"

    @property
    def age_in_days(self):
        from datetime import date
        return (date.today() - self.date_of_birth).days

    @property
    def age_display(self):
        days = self.age_in_days
        years = days // 365
        months = (days % 365) // 30
        if years > 0:
            return f"{years} year(s) {months} month(s)"
        return f"{months} month(s)"


class OwnershipRecord(models.Model):
    livestock = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='ownership_history'
    )
    owner = models.ForeignKey(
        Owner,
        on_delete=models.PROTECT,
        related_name='ownership_records'
    )
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    transfer_reason = models.CharField(
        max_length=50,
        choices=[
            ('purchase', 'Purchase'),
            ('sale', 'Sale'),
            ('gift', 'Gift'),
            ('inheritance', 'Inheritance'),
            ('other', 'Other'),
        ],
        default='purchase'
    )
    transfer_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        null=True,
        blank=True
    )
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']
        verbose_name = 'Ownership Record'
        verbose_name_plural = 'Ownership Records'

    def __str__(self):
        return f"{self.livestock.tag_number} - {self.owner.full_name} ({self.start_date})"


class FeedSchedule(models.Model):
    livestock = models.ForeignKey(
        Livestock,
        on_delete=models.CASCADE,
        related_name='feed_schedules'
    )
    feed_type = models.CharField(max_length=200)
    quantity = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Quantity in kg"
    )
    frequency = models.CharField(
        max_length=50,
        choices=[
            ('daily', 'Daily'),
            ('twice_daily', 'Twice Daily'),
            ('weekly', 'Weekly'),
            ('as_needed', 'As Needed'),
        ],
        default='daily'
    )
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-start_date']
        verbose_name = 'Feed Schedule'
        verbose_name_plural = 'Feed Schedules'

    def __str__(self):
        return f"{self.livestock.tag_number} - {self.feed_type} ({self.get_frequency_display()})"
