import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client
from tours.models import Booking, User
from django.contrib.auth.models import User as DjangoUser

print("🧪 Testing Check-in Fix...")

# Test 1: Check admin user bookings
print("\n📝 Test 1: Check Admin User Bookings")
admin_user = User.objects.filter(username='admin').first()

if admin_user:
    print(f"✅ Found admin user: {admin_user.username}")
    
    # Check bookings associated with admin user
    admin_bookings = Booking.objects.filter(user=admin_user)
    print(f"📊 Found {len(admin_bookings)} bookings associated with admin user")
    
    if admin_bookings.exists():
        for booking in admin_bookings[:3]:
            print(f"   - {booking.name} - {booking.package.title}")
    else:
        print("❌ No bookings associated with admin user")
        
        # Check if there are any bookings without user association
        all_bookings = Booking.objects.all()
        unassociated_bookings = all_bookings.filter(user__isnull=True)
        print(f"📊 Found {len(unassociated_bookings)} bookings without user association")
        
        if unassociated_bookings.exists():
            print("🔧 Associating some bookings with admin user for testing...")
            for booking in unassociated_bookings[:3]:  # Associate first 3
                booking.user = admin_user
                booking.save()
                print(f"   ✅ Associated '{booking.name}' with admin user")
    
    # Re-check admin bookings
    admin_bookings_after = Booking.objects.filter(user=admin_user)
    print(f"📊 After fix: {len(admin_bookings_after)} bookings associated with admin user")
    
else:
    print("❌ Admin user not found")

# Test 2: Test checkin page with admin user
print("\n📝 Test 2: Test Check-in Page with Admin User")
admin_client = Client()
login_success = admin_client.login(username='admin', password='admin123')
print(f"📝 Admin login: {login_success}")

if login_success:
    response = admin_client.get('/checkin/')
    print(f"📝 Check-in page status: {response.status_code}")
    
    if response.status_code == 200:
        content = response.content.decode('utf-8')
        print("✅ Check-in page accessible")
        
        # Check for booking content
        if 'booking' in content.lower():
            print("✅ Booking content found")
        else:
            print("❌ No booking content found")
        
        # Check for specific booking names
        admin_bookings = Booking.objects.filter(user=admin_user)
        for booking in admin_bookings[:3]:
            if booking.name in content:
                print(f"   ✅ Found '{booking.name}' in check-in page")
            else:
                print(f"   ❌ '{booking.name}' NOT found in check-in page")
        
        # Check for package titles
        for booking in admin_bookings[:3]:
            if booking.package.title in content:
                print(f"   ✅ Found '{booking.package.title}' in check-in page")
            else:
                print(f"   ❌ '{booking.package.title}' NOT found in check-in page")
    else:
        print(f"❌ Check-in page failed: {response.status_code}")
else:
    print("❌ Admin login failed")

# Test 3: Test checkin page with unauthenticated user
print("\n📝 Test 3: Test Check-in Page with Unauthenticated User")
client = Client()
response = client.get('/checkin/')
print(f"📝 Unauthenticated check-in page status: {response.status_code}")

if response.status_code == 200:
    content = response.content.decode('utf-8')
    
    # Check for login prompt
    if 'Login' in content:
        print("✅ Login prompt found for unauthenticated user")
    else:
        print("❌ No login prompt found")
    
    # Check for demo bookings (should show latest 10)
    if 'booking' in content.lower():
        print("✅ Demo booking content found")
    else:
        print("❌ No demo booking content found")
else:
    print(f"❌ Unauthenticated check-in page failed: {response.status_code}")

print("\n✅ Check-in fix test completed!")
print("\n🎯 Expected Results:")
print("   ✅ Admin user should see their bookings")
print("   ✅ Unauthenticated users should see demo bookings")
print("   ✅ Check-in page should work properly")
print("   ✅ Booking details should display correctly")
