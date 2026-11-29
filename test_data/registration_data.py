import uuid

def generate_registration_data():
    return {
    "first_name":"Automation",
    "last_name":"Test",
    "email":f"automation.{uuid.uuid4().hex[:8]}@example.com",
    "password":"Test@12345"
}

EXISTING_EMAIL_DATA={
    "first_name":"Automation",
    "last_name":"Test",
    "email":"existing_user@example.com",
    "password":"Test@12345"
}

INVALID_EMAIL_DATA = [
    "automationexample.com",
    "automation@",
    "@example.com",
    "automation@example",
    "automation example@example.com",
    "automation@@example.com",
    "automation@.com",
    "automation@example..com"
]

PASSWORD_COMPLEXITY_DATA = [
    "abcdef1@",  # No uppercase letter
    "ABCDEF1@",  # No lowercase letter
    "Abcdefg@",  # No number
    "Abcdef12"   # No special character
]