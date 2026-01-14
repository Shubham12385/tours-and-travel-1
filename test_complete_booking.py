import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client
from tours.models import Package, Booking

print("🧪 Testing Complete Booking System...")

client = Client()

# Test 1: Check packages exist
packages = Package.objects.all()
print(f"📦 Available packages: {packages.count()}")

if packages.exists():
    package = packages.first()
    print(f"✅ Test Package: {package.title} - ₹{package.price}")
    
    # Test 2: Test booking submission
    booking_data = {
        'name': 'Test Customer',
        'email': 'test@completebooking.com',
        'phone': '9876543210',
        'persons': 2
    }
    
    try:
        response = client.post(f'/package/{package.id}/book/', data=booking_data)
        print(f"📝 Booking submission status: {response.status_code}")
        
        if response.status_code == 302:  # Redirect means success
            print("✅ Booking successful - redirected to thanks page")
            
            # Check if booking was created
            bookings = Booking.objects.filter(name='Test Customer')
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
                print(f"   👤 User: {booking.user.username if booking.user else 'Guest'}")
                print(f"   📅 Status: {booking.status if hasattr(booking, 'status') else 'N/A'}")
            else:
                print("❌ Booking not found in database")
        else:
            print(f"❌ Booking submission failed with status: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error testing booking: {e}")

# Test 3: Check admin panel visibility
print(f"\n📊 Total Bookings in Admin Panel: {Booking.objects.count()}")

print("\n✅ Complete booking system test finished!")
