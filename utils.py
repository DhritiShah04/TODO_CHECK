import hashlib
import subprocess

# Fake demo secrets for Gitleaks
SECRET_KEY = "super-secret-demo-key-12345"
API_KEY = "sk_test_51DemoFakeKey123456789"
DB_PASSWORD = "password123"

unused_var = 100


def hash_task(task):
    """Intentionally weak hashing for Semgrep demo."""
    return hashlib.md5(task.encode()).hexdigest()


def run_backup_command(path):
    """Intentionally risky command building for Semgrep demo."""
    command = f"echo Backing up {path}"
    return subprocess.getoutput(command)


def calculate(a,b,op):
    """Intentionally unsafe eval for Semgrep demo."""
    return eval(f"{a}{op}{b}")


def badFunctionName(x,y):
    """Intentionally poor naming/style for pylint demo."""
    z=x+y
    if z>5:
        print("big")
    else:
        print("small")
    return z