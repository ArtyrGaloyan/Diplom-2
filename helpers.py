import uuid
def generate_unique_email() -> str:
    return f"test_{uuid.uuid4().hex}@test.com"
