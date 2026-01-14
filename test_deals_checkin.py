import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client
from tours.models import Package, Booking

print("🧪 Testing Deals and Check-in Buttons...")

# Test 1: Test deals page
print("\n📝 Test 1: Deals Page")
client = Client()
response = client.get('/deals/')
print(f"📝 Deals page status: {response.status_code}")

if response.status_code == 200:
    content = response.content.decode('utf-8')
    print("✅ Deals page accessible")
    
    # Check for deals content
    if 'Deals' in content:
        print("✅ Deals content found")
    else:
        print("❌ Deals content NOT found")
    
    # Check for packages
    packages = Package.objects.filter(price__lt=50000)
    print(f"📦 Found {len(packages)} packages under ₹50,000")
    
    for package in packages[:3]:  # Show first 3
        if package.title in content:
            print(f"   ✅ {package.title} found on deals page")
        else:
            print(f"   ❌ {package.title} NOT found on deals page")
    
    # Check for template structure
    if 'tours/deals.html' in content or 'deals' in content.lower():
        print("✅ Deals template structure found")
    else:
        print("❌ Deals template structure NOT found")
        
elif response.status_code == 404:
    print("❌ Deals page not found (404)")
elif response.status_code == 500:
    print("❌ Deals page server error (500)")
else:
    print(f"❌ Deals page failed with status: {response.status_code}")

# Test 2: Test checkin page
print("\n📝 Test 2: Check-in Page")
response = client.get('/checkin/')
print(f"📝 Check-in page status: {response.status_code}")

if response.status_code == 200:
    content = response.content.decode('utf-8')
    print("✅ Check-in page accessible")
    
    # Check for checkin content
    if 'Check' in content or 'checkin' in content.lower():
        print("✅ Check-in content found")
    else:
        print("❌ Check-in content NOT found")
    
    # Check for bookings (if authenticated)
    print("🔍 Testing with unauthenticated user")
    if 'login' in content.lower():
        print("✅ Login prompt found for unauthenticated user")
    else:
        print("❌ No login prompt found")
        
elif response.status_code == 404:
    print("❌ Check-in page not found (404)")
elif response.status_code == 500:
    print("❌ Check-in page server error (500)")
else:
    print(f"❌ Check-in page failed with status: {response.status_code}")

# Test 3: Test checkin page with authenticated user
print("\n📝 Test 3: Check-in Page with Authenticated User")
admin_client = Client()
login_success = admin_client.login(username='admin', password='admin123')
print(f"📝 Admin login: {login_success}")

if login_success:
    response = admin_client.get('/checkin/')
    print(f"📝 Authenticated check-in page status: {response.status_code}")
    
    if response.status_code == 200:
        content = response.content.decode('utf-8')
        print("✅ Authenticated check-in page accessible")
        
        # Check for bookings
        bookings = Booking.objects.filter(user__username='admin')
        print(f"📊 Found {len(bookings)} bookings for admin user")
        
        for booking in bookings[:3]:  # Show first 3
            if booking.name in content:
                print(f"   ✅ {booking.name} found on check-in page")
            else:
                print(f"   ❌ {booking.name} NOT found on check-in page")
        
        # Check for booking details
        if 'booking' in content.lower():
            print("✅ Booking information found")
        else:
            print("❌ No booking information found")
    else:
        print(f"❌ Authenticated check-in page failed: {response.status_code}")
else:
    print("❌ Admin login failed")

# Test 4: Test navigation links
print("\n📝 Test 4: Navigation Links")
response = client.get('/')
print(f"📝 Home page status: {response.status_code}")

if response.status_code == 200:
    content = response.content.decode('utf-8')
    
    # Check for deals link
    if 'deals' in content.lower():
        print("✅ Deals link found in navigation")
    else:
        print("❌ Deals link NOT found in navigation")
    
    # Check for checkin link
    if 'checkin' in content.lower():
        print("✅ Check-in link found in navigation")
    else:
        print("❌ Check-in link NOT found in navigation")
    
    # Check for URL patterns
    if '/deals/' in content:
        print("✅ Deals URL found in navigation")
    else:
        print("❌ Deals URL NOT found in navigation")
    
    if '/checkin/' in content:
        print("✅ Check-in URL found in navigation")
    else:
        print("❌ Check-in URL NOT found in navigation")

# Test 5: Test template files exist
print("\n📝 Test 5: Template Files")
import os

templates_dir = 'c:/Users/SHREE/OneDrive/Documents/proj/tt/travel_site/templates/tours'

deals_template = os.path.join(templates_dir, 'deals.html')
checkin_template = os.path.join(templates_dir, 'checkin.html')

if os.path.exists(deals_template):
    print("✅ deals.html template exists")
else:
    print("❌ deals.html template NOT found")

if os.path.exists(checkin_template):
    print("✅ checkin.html template exists")
else:
    print("❌ checkin.html template NOT found")

print("\n✅ Deals and Check-in test completed!")
print("\n🎯 Expected Results:")
print("   ✅ Deals page should show packages under ₹50,000")
print("   ✅ Check-in page should show user bookings")
print("   ✅ Navigation links should work properly")
print("   ✅ Template files should exist")
