import os
import sys
from pathlib import Path
import django

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()


def ensure_user(username: str, password: str):
    if not User.objects.filter(username=username).exists():
        User.objects.create_user(username=username, password=password)
        print(f"Created user: {username}")
    else:
        print(f"User exists: {username}")


def main():
    ensure_user("alice", "pass1234")
    ensure_user("bob", "pass1234")
    print("Demo users are ready: alice, bob (password: pass1234)")


if __name__ == "__main__":
    main()