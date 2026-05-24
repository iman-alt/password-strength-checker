import re
import random
import string

def check_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("12+ characters makes it much stronger")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character (!@#$%^&*)")

    common = ["password", "123456", "qwerty", "abc123", "letmein", "admin"]
    if password.lower() in common:
        score = 0
        feedback = ["This is a commonly used password — never use it"]

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score <= 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return score, strength, feedback

def generate_password(length=16):
    chars = string.ascii_letters + string.digits + "!@#$%^&*()"
    return "".join(random.choice(chars) for _ in range(length))

def main():
    print("=== Password Strength Checker ===\n")

    while True:
        print("1. Check a password")
        print("2. Generate a strong password")
        print("0. Exit\n")

        choice = input("Choose an option: ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            password = input("Enter password: ").strip()
            score, strength, feedback = check_strength(password)

            print(f"\nStrength: {strength} ({score}/6)")
            print("-" * 30)

            if feedback:
                print("Suggestions:")
                for tip in feedback:
                    print(f"  • {tip}")
            else:
                print("Great password! No suggestions.")
            print()

        elif choice == "2":
            length = input("Password length (default 16): ").strip()
            length = int(length) if length.isdigit() else 16
            pwd = generate_password(length)
            print(f"\nGenerated: {pwd}")
            score, strength, _ = check_strength(pwd)
            print(f"Strength: {strength} ({score}/6)\n")
        else:
            print("Invalid option.\n")

if __name__ == "__main__":
    main()