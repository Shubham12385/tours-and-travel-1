import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client

print("🧪 Testing Logout Functionality...")

client = Client()

# Test 1: Try to access logout page
response = client.get('/logout/')
print(f"📝 Logout page status: {response.status_code}")

if response.status_code == 200:
    print("✅ Logout page accessible")
    
    # Check if logout form is present
    content = response.content.decode('utf-8')
    if 'csrfmiddlewaretoken' in content.lower():
        print("✅ CSRF token found - form should work")
    else:
        print("❌ CSRF token not found")
        
    # Test 2: Try to logout
    logout_response = client.post('/logout/')
    print(f"📝 Logout POST status: {logout_response.status_code}")
    
    if logout_response.status_code == 302:
        print("✅ Logout successful - redirected to home")
    else:
        print(f"❌ Logout failed with status: {logout_response.status_code}")
        print("Response content preview:")
        print(logout_response.content.decode('utf-8')[:200])

print("\n✅ Logout test completed!")
