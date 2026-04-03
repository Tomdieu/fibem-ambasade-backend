#!/usr/bin/env python3
"""
API Setup Verification Script
Tests that the backend API is properly configured.
"""

import os
import sys
import django
from pathlib import Path

# Add the backend directory to the Python path
backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token
from api.models import UserProfile, VisaRequest, Appointment, ContactMessage, TimeSlot

def check_setup():
    """Verify the API setup."""
    print("\n" + "="*60)
    print("FIBEM Ambassade Backend API - Setup Verification")
    print("="*60 + "\n")
    
    # Check Django
    print("✓ Django setup successful")
    
    # Check installed apps
    from django.conf import settings
    required_apps = ['rest_framework', 'rest_framework.authtoken', 'corsheaders', 'api']
    for app in required_apps:
        if app in settings.INSTALLED_APPS:
            print(f"✓ App '{app}' is installed")
        else:
            print(f"✗ App '{app}' is NOT installed")
    
    # Check database
    print("\nDatabase Status:")
    try:
        user_count = User.objects.count()
        print(f"✓ Database connected - {user_count} users found")
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False
    
    # Check initial users
    print("\nInitial Users:")
    initial_emails = ['admin@ambassade.gw', 'agent@ambassade.gw', 'citoyen@test.fr']
    for email in initial_emails:
        try:
            user = User.objects.get(username=email)
            profile = user.profile
            token = Token.objects.get(user=user)
            print(f"  ✓ {email} ({profile.role}) - Token: {token.key[:20]}...")
        except User.DoesNotExist:
            print(f"  ✗ {email} not found")
        except Exception as e:
            print(f"  ✗ Error checking {email}: {e}")
    
    # Check API URLs
    print("\nAPI Routes:")
    try:
        from django.urls import get_resolver
        resolver = get_resolver()
        api_patterns = [pattern for pattern in str(resolver.url_patterns) if 'api' in str(pattern)]
        print(f"✓ API routes registered ({len(api_patterns)} patterns found)")
        print("  Key endpoints:")
        print("  - /api/auth/register/")
        print("  - /api/auth/login/")
        print("  - /api/auth/logout/")
        print("  - /api/users/profile/")
        print("  - /api/visa-requests/")
        print("  - /api/appointments/")
        print("  - /api/contact-messages/")
    except Exception as e:
        print(f"✗ Error checking routes: {e}")
    
    # Check models
    print("\nDatabase Models:")
    models = [UserProfile, VisaRequest, Appointment, ContactMessage, TimeSlot]
    for model in models:
        try:
            count = model.objects.count()
            print(f"✓ {model.__name__}: {count} records")
        except Exception as e:
            print(f"✗ {model.__name__}: {e}")
    
    print("\n" + "="*60)
    print("Setup verification complete!")
    print("="*60 + "\n")
    
    print("To start the development server, run:")
    print("  python manage.py runserver")
    print("\nTo test the API, run:")
    print("  python api_test.py")
    print("\n")
    
    return True

if __name__ == '__main__':
    check_setup()
