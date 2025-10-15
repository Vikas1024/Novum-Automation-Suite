import random
import string
import uuid

def random_username(prefix="user"):
    """Generate a unique username with a given prefix."""
    return f"{prefix}_{uuid.uuid4().hex[:8]}"

def random_email(domain="example.com"):
    """Generate a unique random email address."""
    name = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{name}@{domain}"

def random_password(length=10):
    """Generate a secure random password."""
    chars = string.ascii_letters + string.digits + "!@#$%^&*()"
    return ''.join(random.choices(chars, k=length))
