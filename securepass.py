import secrets
import string
import re
import argparse
import getpass


# =================================
# SECUREPASS PASSWORD SECURITY TOOL
# =================================

APP_NAME = "SecurePass"
VERSION = "1.0.0"


COMMON_PASSWORDS = {
    "password",
    "password123",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "letmein",
    "welcome",
    "iloveyou",
    "abc123",
    "111111",
    "000000"
}


def banner():
    print("=" * 45)
    print("          SECUREPASS v1.0")
    print("       PASSWORD SECURITY TOOL")
    print("=" * 45)


# =================================
# PASSWORD STRENGTH TESTER
# =================================

def test_password(password):

    score = 0
    feedback = []

    length = len(password)

    # Length check
    if length >= 16:
        score += 2
    elif length >= 12:
        score += 1
    else:
        feedback.append(
            "Use at least 12 characters."
        )

    # Uppercase
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append(
            "Add uppercase letters."
        )

    # Lowercase
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append(
            "Add lowercase letters."
        )

    # Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append(
            "Include numbers."
        )

    # Special characters
    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1
    else:
        feedback.append(
            "Include special characters."
        )

    # Common password check
    if password.lower() in COMMON_PASSWORDS:
        score = 0
        feedback.append(
            "This is a commonly used password."
        )

    # Repeated character check
    if re.search(r"(.)\1{3,}", password):
        score -= 1
        feedback.append(
            "Avoid excessive repeated characters."
        )

    # Sequential patterns
    if re.search(
        r"0123|1234|2345|3456|4567|5678|6789",
        password
    ):
        score -= 1
        feedback.append(
            "Avoid predictable number sequences."
        )

    score = max(0, min(score, 6))

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MODERATE"
    else:
        strength = "STRONG"

    print("\nPASSWORD SECURITY REPORT")
    print("-" * 35)

    print(f"Password length: {length}")
    print(f"Security score: {score}/6")
    print(f"Strength: {strength}")

    if feedback:
        print("\nRECOMMENDATIONS:")

        for item in feedback:
            print(f"- {item}")

    else:
        print("\nNo basic improvements detected.")

    print("-" * 35)

    print(
        "Note: This is a basic heuristic, "
        "not a guarantee of password security."
    )


# =================================
# SECURE PASSWORD GENERATOR
# =================================

def generate_password(length=20):

    if length < 12 or length > 128:
        raise ValueError(
            "Password length must be between 12 and 128."
        )

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    numbers = string.digits
    symbols = "!@#$%^&*()-_=+?"

    all_characters = (
        lowercase + uppercase + numbers + symbols
    )

    # Guarantee at least one character per category
    password = [
        secrets.choice(lowercase),
        secrets.choice(uppercase),
        secrets.choice(numbers),
        secrets.choice(symbols)
    ]

    # Fill remaining positions
    for _ in range(length - 4):
        password.append(
            secrets.choice(all_characters)
        )

    # Securely randomize character positions
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# =================================
# MAIN APPLICATION
# =================================

def main():

    parser = argparse.ArgumentParser(
        description="SecurePass Password Security Toolkit"
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {VERSION}"
    )

    subparsers = parser.add_subparsers(
        dest="command"
    )

    # Generate command
    generator = subparsers.add_parser(
        "generate",
        help="Generate a secure random password"
    )

    generator.add_argument(
        "-l",
        "--length",
        type=int,
        default=20,
        help="Password length (12-128)"
    )

    # Test command
    subparsers.add_parser(
        "test",
        help="Test password strength"
    )

    args = parser.parse_args()

    banner()

    if args.command == "generate":

        try:
            password = generate_password(args.length)

            print("\nGENERATED PASSWORD")
            print("-" * 35)
            print(password)
            print("-" * 35)

            print("Password generated successfully.")

        except ValueError as error:
            parser.error(str(error))

    elif args.command == "test":

        password = getpass.getpass(
            "\nEnter password to test: "
        )

        if not password:
            print("Password cannot be empty.")
            return

        test_password(password)

    else:

        print("\nAVAILABLE COMMANDS")
        print("1. Generate Password")
        print("2. Test Password Strength")

        choice = input("\nSelect an option: ")

        if choice == "1":

            try:
                length = int(
                    input("Enter password length (12-128): ")
                )

                password = generate_password(length)

                print("\nGenerated Password:")
                print(password)

            except ValueError:
                print("Invalid password length.")

        elif choice == "2":

            password = getpass.getpass(
                "Enter password to test: "
            )

            if password:
                test_password(password)
            else:
                print("Password cannot be empty.")

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()