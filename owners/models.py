from django.db import models
from django.core.validators import EmailValidator, RegexValidator

class Owner(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    phone = models.CharField(
        max_length=20,
        validators=[RegexValidator(regex=r'^\+?1?\d{9,15}$', message="Enter a valid phone number")],
        blank=True
    )
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=50, blank=True)
    zip_code = models.CharField(max_length=10, blank=True)
    country = models.CharField(max_length=100, default='USA')
    notes = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['last_name', 'first_name']
        verbose_name = 'Owner'
        verbose_name_plural = 'Owners'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def livestock_count(self):
        from livestock.models import Livestock
        return Livestock.objects.filter(current_owner=self, status='alive').count()


class Location(models.Model):
    name = models.CharField(max_length=200)
    location_type = models.CharField(
        max_length=50,
        choices=[
            ('barn', 'Barn'),
            ('pasture', 'Pasture'),
            ('pen', 'Pen'),
            ('stable', 'Stable'),
            ('field', 'Field'),
            ('other', 'Other'),
        ],
        default='barn'
    )
    capacity = models.PositiveIntegerField(help_text="Maximum number of animals")
    description = models.TextField(blank=True)
    address = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Location'
        verbose_name_plural = 'Locations'

    def __str__(self):
        return f"{self.name} ({self.get_location_type_display()})"

    @property
    def current_occupancy(self):
        from livestock.models import Livestock
        return Livestock.objects.filter(location=self, status='alive').count()

    @property
    def occupancy_percentage(self):
        if self.capacity > 0:
            return (self.current_occupancy / self.capacity) * 100
        return 0
