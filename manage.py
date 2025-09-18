from app import create_app
from app.services.auth import seed_default_admin

app = create_app()

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else None
    if cmd == "seed-admin":
        with app.app_context():
            created = seed_default_admin()
        print("Seeded" if created else "Admin already exists or missing env vars")
    else:
        print("Usage: python manage.py seed-admin")
