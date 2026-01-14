import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client
from tours.models import Package

print("🧪 Testing Final Booking System...")

client = Client()

# Test 1: Get a package
packages = Package.objects.all()
if packages.exists():
    package = packages.first()
    print(f"✅ Test Package: {package.title}")
    
    # Test 2: Test complete booking flow
    booking_data = {
        'name': 'Final Test User',
        'email': 'final@test.com',
        'phone': '9613139612',
        'persons': '2'
    }
    
    print(f"📝 Submitting booking with data: {booking_data}")
    response = client.post(f'/package/{package.id}/book/', data=booking_data)
    print(f"📝 Response status: {response.status_code}")
    
    if response.status_code == 302:  # Redirect means success
        print("✅ SUCCESS: Booking completed and redirected to thanks page")
        
        # Check if booking was created
        from tours.models import Booking
        bookings = Booking.objects.filter(name='Final Test User')
        if bookings.exists():
            booking = bookings.first()
            print(f"✅ Booking found in database:")
            print(f"   📋 ID: {booking.id}")
            print(f"   👤 Name: {booking.name}")
            print(f"   📧 Email: {booking.email}")
            print(f"   📱 Phone: {booking.phone}")
            print(f"   👥 Persons: {booking.persons}")
            print(f"   🎯 Package: {booking.package.title}")
            print(f"   💰 Total Price: ₹{booking.package.price * booking.persons}")
            print("   ✅ Booking system working correctly!")
        else:
            print("❌ Booking not found in database")
    else:
        print(f"❌ No packages found")

print("\n✅ Final booking system test completed!")
