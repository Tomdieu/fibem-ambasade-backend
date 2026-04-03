#!/usr/bin/env python3
"""
Generate tokens for initial test users
"""

import os
import sys
import django
from pathlib import Path

backend_dir = Path(__file__).parent
sys.path.insert(0, str(backend_dir))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from django.contrib.auth.models import User
from rest_framework.authtoken.models import Token

def generate_tokens():
    """Generate tokens for initial users."""
    print("\n" + "="*60)
    print("Generating Test Tokens")
    print("="*60 + "\n")
    
    initial_emails = ['admin@ambassade.gw', 'agent@ambassade.gw', 'citoyen@test.fr']
    
    for email in initial_emails:
        try:
            user = User.objects.get(username=email)
            token, created = Token.objects.get_or_create(user=user)
            status = "Created" if created else "Exists"
            print(f"✓ {email}")
            print(f"  Token ({status}): {token.key}")
            print()
        except User.DoesNotExist:
            print(f"✗ {email} not found")
    
    print("="*60)
    print("Token generation complete!")
    print("="*60 + "\n")

if __name__ == '__main__':
    generate_tokens()
