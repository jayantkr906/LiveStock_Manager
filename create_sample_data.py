from django.core.management import setup_environ
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'livestock_manager.settings')
django.setup()

from owners.models import Owner, Location
from livestock.models import Livestock
from datetime import date, timedelta

print("Creating sample data...")

owner1 = Owner.objects.create(
    first_name="John",
    last_name="Smith",
    email="john.smith@email.com",
    phone="+1234567890",
    address="123 Farm Road",
    city="Springfield",
    state="IL",
    zip_code="62701",
    country="USA",
    notes="Primary livestock owner"
)

owner2 = Owner.objects.create(
    first_name="Sarah",
    last_name="Johnson",
    email="sarah.j@email.com",
    phone="+1234567891",
    address="456 Ranch Avenue",
    city="Austin",
    state="TX",
    zip_code="73301",
    country="USA"
)

owner3 = Owner.objects.create(
    first_name="Michael",
    last_name="Brown",
    email="m.brown@email.com",
    phone="+1234567892",
    address="789 Pasture Lane",
    city="Nashville",
    state="TN",
    zip_code="37201",
    country="USA"
)

print(f"Created {Owner.objects.count()} owners")

barn1 = Location.objects.create(
    name="Main Barn",
    location_type="barn",
    capacity=50,
    description="Primary livestock housing facility",
    address="123 Farm Road, Springfield, IL"
)

pasture1 = Location.objects.create(
    name="North Pasture",
    location_type="pasture",
    capacity=100,
    description="Open grazing area"
)

stable1 = Location.objects.create(
    name="Horse Stable",
    location_type="stable",
    capacity=20,
    description="Dedicated horse stables"
)

print(f"Created {Location.objects.count()} locations")

livestock_data = [
    {
        "tag_number": "COW001",
        "name": "Bessie",
        "animal_type": "cattle",
        "breed": "Holstein",
        "gender": "female",
        "date_of_birth": date.today() - timedelta(days=730),
        "color": "Black and White",
        "weight": 450.5,
        "current_owner": owner1,
        "location": barn1,
        "status": "alive"
    },
    {
        "tag_number": "COW002",
        "name": "Thunder",
        "animal_type": "cattle",
        "breed": "Angus",
        "gender": "male",
        "date_of_birth": date.today() - timedelta(days=1095),
        "color": "Black",
        "weight": 650.0,
        "current_owner": owner1,
        "location": pasture1,
        "status": "alive"
    },
    {
        "tag_number": "HORSE001",
        "name": "Spirit",
        "animal_type": "horse",
        "breed": "Arabian",
        "gender": "male",
        "date_of_birth": date.today() - timedelta(days=1825),
        "color": "Bay",
        "weight": 450.0,
        "current_owner": owner2,
        "location": stable1,
        "status": "alive"
    },
    {
        "tag_number": "HORSE002",
        "name": "Luna",
        "animal_type": "horse",
        "breed": "Quarter Horse",
        "gender": "female",
        "date_of_birth": date.today() - timedelta(days=1460),
        "color": "Chestnut",
        "weight": 480.0,
        "current_owner": owner2,
        "location": stable1,
        "status": "alive"
    },
    {
        "tag_number": "SHEEP001",
        "animal_type": "sheep",
        "breed": "Merino",
        "gender": "female",
        "date_of_birth": date.today() - timedelta(days=365),
        "color": "White",
        "weight": 65.0,
        "current_owner": owner3,
        "location": pasture1,
        "status": "alive"
    },
    {
        "tag_number": "SHEEP002",
        "animal_type": "sheep",
        "breed": "Merino",
        "gender": "male",
        "date_of_birth": date.today() - timedelta(days=500),
        "color": "White",
        "weight": 75.0,
        "current_owner": owner3,
        "location": pasture1,
        "status": "alive"
    },
    {
        "tag_number": "PIG001",
        "name": "Porky",
        "animal_type": "pig",
        "breed": "Yorkshire",
        "gender": "male",
        "date_of_birth": date.today() - timedelta(days=180),
        "color": "Pink",
        "weight": 120.0,
        "current_owner": owner1,
        "location": barn1,
        "status": "alive"
    },
    {
        "tag_number": "GOAT001",
        "name": "Billy",
        "animal_type": "goat",
        "breed": "Boer",
        "gender": "male",
        "date_of_birth": date.today() - timedelta(days=400),
        "color": "White and Brown",
        "weight": 55.0,
        "current_owner": owner3,
        "location": pasture1,
        "status": "alive"
    },
]

for data in livestock_data:
    Livestock.objects.create(**data)

print(f"Created {Livestock.objects.count()} livestock")
print("\nSample data creation completed!")
print("\nLogin credentials:")
print("Username: admin")
print("Password: admin")
