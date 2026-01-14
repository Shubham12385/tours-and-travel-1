import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client

print("🧪 Checking Template Content...")

# Test the checkin page content
admin_client = Client()
login_success = admin_client.login(username='admin', password='admin123')

if login_success:
    response = admin_client.get('/checkin/')
    print(f"📝 Check-in page status: {response.status_code}")
    
    if response.status_code == 200:
        content = response.content.decode('utf-8')
        
        # Save content to file for inspection
        with open('checkin_debug.html', 'w', encoding='utf-8') as f:
            f.write(content)
        
        print("✅ Content saved to checkin_debug.html")
        
        # Check key elements
        checks = {
            'DOCTYPE html': 'HTML structure',
            'navbar': 'Navigation bar',
            'Your Bookings': 'Bookings section',
            'booking-card': 'Booking card structure',
            'admin': 'Admin user name',
            'Dubai': 'Dubai package',
            'Singapore': 'Singapore package',
            'footer': 'Footer'
        }
        
        print("\n📋 Template Elements Check:")
        for element, description in checks.items():
            if element in content:
                print(f"✅ {description}: Found")
            else:
                print(f"❌ {description}: NOT found")
        
        # Show first 1000 characters
        print(f"\n📄 First 1000 characters of content:")
        print("=" * 50)
        print(content[:1000])
        print("=" * 50)
        
        # Check for any error messages
        if 'error' in content.lower() or 'exception' in content.lower():
            print("\n⚠️  Found potential error in content")
            error_start = content.lower().find('error')
            if error_start != -1:
                error_snippet = content[max(0, error_start-100):error_start+200]
                print(f"Error snippet: {error_snippet}")
        
        # Check if it's the right template
        if 'Check-in - Mato Tours' in content:
            print("✅ Correct template loaded")
        else:
            print("❌ Wrong template or template not loaded properly")
            
    else:
        print(f"❌ Check-in page failed: {response.status_code}")
else:
    print("❌ Admin login failed")

print("\n✅ Template content check completed!")
