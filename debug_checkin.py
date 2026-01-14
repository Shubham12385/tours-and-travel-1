import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client
from tours.models import Booking, User
from tours.views import checkin
from django.http import HttpRequest

print("🧪 Debugging Check-in View...")

# Test 1: Direct view test
print("\n📝 Test 1: Direct View Test")
admin_user = User.objects.filter(username='admin').first()

if admin_user:
    print(f"✅ Found admin user: {admin_user.username}")
    
    # Create a mock request
    request = HttpRequest()
    request.user = admin_user
    
    # Call the view directly
    try:
        response = checkin(request)
        print(f"✅ View executed successfully")
        print(f"📝 Response status: {response.status_code}")
        
        # Check context data
        if hasattr(response, 'context_data'):
            context = response.context_data
            if 'bookings' in context:
                bookings = context['bookings']
                print(f"📊 Found {len(bookings)} bookings in context")
                
                for booking in bookings[:3]:
                    print(f"   - {booking.name} - {booking.package.title}")
            else:
                print("❌ No 'bookings' key in context")
        else:
            print("❌ No context_data in response")
            
    except Exception as e:
        print(f"❌ View execution failed: {e}")

# Test 2: Check booking data
print("\n📝 Test 2: Check Booking Data")
admin_bookings = Booking.objects.filter(user=admin_user)
print(f"📊 Total admin bookings: {len(admin_bookings)}")

for i, booking in enumerate(admin_bookings[:3]):
    print(f"\n🔍 Booking {i+1}:")
    print(f"   Name: {booking.name}")
    print(f"   Package: {booking.package.title}")
    print(f"   User: {booking.user.username if booking.user else 'None'}")
    print(f"   Total Price: {getattr(booking, 'total_price', 'Not set')}")
    print(f"   Package Price: {booking.package.price}")
    print(f"   Persons: {booking.persons}")
    
    # Calculate expected total price
    expected_total = booking.package.price * booking.persons
    print(f"   Expected Total: ₹{expected_total}")

# Test 3: Test template rendering
print("\n📝 Test 3: Test Template Rendering")
admin_client = Client()
login_success = admin_client.login(username='admin', password='admin123')

if login_success:
    response = admin_client.get('/checkin/')
    print(f"📝 Check-in page status: {response.status_code}")
    
    if response.status_code == 200:
        content = response.content.decode('utf-8')
        
        # Check for template structure
        if 'booking-card' in content:
            print("✅ Booking card structure found")
        else:
            print("❌ No booking card structure found")
        
        if 'Your Bookings' in content:
            print("✅ 'Your Bookings' title found")
        else:
            print("❌ 'Your Bookings' title NOT found")
        
        # Check for any booking-related content
        booking_keywords = ['booking', 'package', 'Dubai', 'Singapore']
        found_keywords = []
        for keyword in booking_keywords:
            if keyword in content:
                found_keywords.append(keyword)
        
        if found_keywords:
            print(f"✅ Found booking keywords: {found_keywords}")
        else:
            print("❌ No booking keywords found")
        
        # Show a snippet of the content around where bookings should be
        if 'Your Bookings' in content:
            start = content.find('Your Bookings')
            snippet = content[start:start+500]
            print(f"📄 Content snippet:\n{snippet}")
    else:
        print(f"❌ Check-in page failed: {response.status_code}")

print("\n✅ Check-in debug completed!")
print("\n🎯 Expected Results:")
print("   ✅ View should execute without errors")
print("   ✅ Context should contain bookings data")
print("   ✅ Template should render booking cards")
print("   ✅ Booking details should be displayed")
