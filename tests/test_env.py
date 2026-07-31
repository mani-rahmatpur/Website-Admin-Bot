from core.auth import AuthManager

auth = AuthManager()

result = auth.verify_password(
    12345,
    "YourStrongPassword123"
)

print(result)