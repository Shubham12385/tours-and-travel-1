import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client
from tours.models import Package

print("🧪 Testing Booking Form...")

client = Client()

# Test 1: Get a package
packages = Package.objects.all()
if packages.exists():
    package = packages.first()
    print(f"✅ Test Package: {package.title}")
    
    # Test 2: Test GET request to booking page
    response = client.get(f'/package/{package.id}/book/')
    print(f"📝 GET request status: {response.status_code}")
    
    if response.status_code == 200:
        # Test 3: Check if form is present
        content = response.content.decode('utf-8')
        if '<form method="post"' in content:
            print("✅ Form found in page")
        else:
            print("❌ Form NOT found in page")
            
        # Test 4: Test POST request with complete data
        booking_data = {
            'name': 'Test User',
            'email': 'test@booking.com',
            'phone': '9876543210',
            'persons': '2',
            'payment_method': 'upi'
        }
        
        print(f"📝 Submitting form with data: {booking_data}")
        response = client.post(f'/package/{package.id}/book/', data=booking_data)
        print(f"📝 POST request status: {response.status_code}")
        
        if response.status_code == 302:
            print("✅ Form submission successful - redirected to thanks page")
        else:
            print(f"❌ Form submission failed with status: {response.status_code}")
            # Check response content for errors
            if response.status_code == 200:
                content = response.content.decode('utf-8')
                print("Response content preview:")
                print(content[:500])  # Show first 500 chars
                if 'error' in content.lower():
                    print("❌ Error messages found in response")
                else:
                    print("✅ No error messages in response")
    else:
        print(f"❌ GET request failed with status: {response.status_code}")

print("\n✅ Booking form test completed!")
