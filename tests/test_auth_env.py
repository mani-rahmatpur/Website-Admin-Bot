from core.auth import AuthManager

auth = AuthManager()

print(
    auth.verify_password(
        12345,
        "YourStrongPassword123"
    )
)