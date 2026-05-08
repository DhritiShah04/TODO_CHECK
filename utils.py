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
    result = subprocess.run(["echo", "Backing up", path], capture_output=True, text=True)
    return result.stdout


import operator

def calculate(a, b, op):
    ops = {'+': operator.add, '-': operator.sub, '*': operator.mul, '/': operator.truediv}
    if op not in ops:
        raise ValueError(f"Unsupported operator: {op}")
    return ops[op](a, b)

def badFunctionName(x,y):
    """Intentionally poor naming/style for pylint demo."""
    z=x+y
    if z>5:
        print("big")
    else:
        print("small")
    return z