import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from tours.models import Destination, Package

# Create destinations
dubai = Destination.objects.create(name='Dubai')
singapore = Destination.objects.create(name='Singapore')
bangkok = Destination.objects.create(name='Bangkok')
phuket = Destination.objects.create(name='Phuket')
abu_dhabi = Destination.objects.create(name='Abu Dhabi')

# Create packages
Package.objects.create(
    title='Dubai Adventure',
    destination=dubai,
    days=5,
    price=25000,
    description='Experience the best of Dubai with city tours and desert safari'
)

Package.objects.create(
    title='Singapore Fun',
    destination=singapore,
    days=4,
    price=20000,
    description='Explore Singapore\'s amazing attractions and food'
)

Package.objects.create(
    title='Bangkok Explorer',
    destination=bangkok,
    days=3,
    price=15000,
    description='Discover Bangkok\'s temples and street life'
)

Package.objects.create(
    title='Phuket Beach Paradise',
    destination=phuket,
    days=6,
    price=30000,
    description='Relax on beautiful beaches and enjoy water sports'
)

Package.objects.create(
    title='Abu Dhabi Luxury',
    destination=abu_dhabi,
    days=4,
    price=35000,
    description='Experience luxury in the capital of UAE'
)

print("Sample data created successfully!")
