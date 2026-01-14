import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.test import Client
from tours.models import Package

print("🧪 Simple Book Page Test...")

client = Client()

# Test accessing book page directly
try:
    response = client.get('/book/')
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        print("✅ Book page loaded")
        
        # Check content
        content = response.content.decode('utf-8')
        if 'Book Now' in content:
            print("✅ 'Book Now' buttons found in content")
        else:
            print("❌ 'Book Now' buttons NOT found in content")
            
        if 'btn' in content:
            print("✅ 'btn' class found in content")
        else:
            print("❌ 'btn' class NOT found in content")
            
        # Look for booking URLs
        if '/package/' in content:
            print("✅ Booking URLs found in content")
        else:
            print("❌ Booking URLs NOT found in content")
    else:
        print(f"❌ Book page failed with status {response.status_code}")
        
except Exception as e:
    print(f"❌ Error: {e}")

print("Test completed!")
