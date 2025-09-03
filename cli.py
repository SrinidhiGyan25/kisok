import subprocess
import random
import string

def generate_password(length=10):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def ensure_user_exists(username, password):
    """Create a Windows user if it doesn't exist"""
    try:
        # Check if user exists
        result = subprocess.run(["net", "user", username], capture_output=True, text=True)
        if "The user name could not be found" in result.stdout or result.returncode != 0:
            print(f"[ℹ] User {username} not found. Creating it...")
            subprocess.run(["net", "user", username, password, "/add"], check=True)
            subprocess.run(["net", "localgroup", "Users", username, "/add"], check=True)
            print(f"[✔] Created user {username} with password: {password}")
        else:
            print(f"[✔] User {username} already exists.")
    except subprocess.CalledProcessError as e:
        print("[✘] Error while creating user:", e)

def change_password(username, new_password):
    """Change password of an existing Windows user"""
    try:
        subprocess.run(["net", "user", username, new_password], check=True)
        print(f"[✔] Password for {username} changed to: {new_password}")
        return new_password
    except subprocess.CalledProcessError as e:
        print("[✘] Failed to change password:", e)
        return None

if __name__ == "__main__":
    student = "student1"  # username for lab account
    new_pwd = generate_password()

    # Ensure account exists
    ensure_user_exists(student, new_pwd)

    # Rotate password
    change_password(student, new_pwd)

    # Save password in a log file
    with open("passwords.txt", "a") as f:
        f.write(f"{student}: {new_pwd}\n")
