import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'travel_site.settings')
django.setup()

from django.urls import reverse
from tours.models import Package

print("🔍 Debugging Book Page URLs...")

# Test 1: Check if book URL exists
try:
    book_url = reverse('book')
    print(f"✅ Book URL: {book_url}")
except Exception as e:
    print(f"❌ Book URL error: {e}")

# Test 2: Check if booking URLs exist for packages
packages = Package.objects.all()[:3]
for package in packages:
    try:
        booking_url = reverse('booking', args=[package.id])
        print(f"✅ {package.title} booking URL: {booking_url}")
    except Exception as e:
        print(f"❌ {package.title} booking URL error: {e}")

# Test 3: Check URL patterns
from django.urls import get_resolver
from django.urls import Resolver404

resolver = get_resolver()

print("\n📋 Checking URL patterns:")
try:
    # Test book URL resolution
    resolved = resolver.resolve('/book/')
    if resolved:
        print(f"✅ /book/ resolves to: {resolved.url_name}")
        print(f"   Function: {resolved.callback}")
    else:
        print("❌ /book/ could not be resolved")
except Exception as e:
    print(f"❌ URL resolution error: {e}")

print("\n🎯 Debugging completed!")
