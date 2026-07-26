from password_generator import generate_password
from password_checker import check_password_strength
from file_manager import save_password, view_history


def get_yes_no(message):
    """
    Takes Y/N input from the user.
    Returns True for Y and False for N.
    """

    while True:
        choice = input(message).strip().upper()

        if choice == "Y":
            return True

        elif choice == "N":
            return False

        else:
            print("Please enter Y or N.")


while True:

    print("\n" + "=" * 50)
    print("      ENTERPRISE PASSWORD GENERATOR")
    print("=" * 50)

    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. Generate Multiple Passwords")
    print("4. View Password History")
    print("5. Exit")

    print("=" * 50)

    choice = input("Enter your choice: ").strip()

    # ------------------------------
    # Generate Password
    # ------------------------------

    if choice == "1":

        while True:
            try:
                length = int(input("\nEnter password length: "))

                if length < 4:
                    print("Password length must be at least 4.")
                    continue

                break

            except ValueError:
                print("Please enter a valid number.")

        uppercase = get_yes_no("Include Uppercase? (Y/N): ")
        lowercase = get_yes_no("Include Lowercase? (Y/N): ")
        numbers = get_yes_no("Include Numbers? (Y/N): ")
        symbols = get_yes_no("Include Symbols? (Y/N): ")

        if not any([uppercase, lowercase, numbers, symbols]):
            print("\nAt least one character type must be selected.")
            continue

        password = generate_password(
            length,
            uppercase,
            lowercase,
            numbers,
            symbols
        )

        score, strength = check_password_strength(password)

        print("\n" + "=" * 50)
        print("Password Generated Successfully")
        print("=" * 50)
        print(f"Password : {password}")
        print(f"Strength : {strength}")
        print("=" * 50)

        save_password(password, strength)

    # ------------------------------
    # Password Strength Checker
    # ------------------------------

    elif choice == "2":

        password = input("\nEnter password: ")

        score, strength = check_password_strength(password)

        print("\nPassword Strength Report")
        print("-" * 30)
        print(f"Score    : {score}/6")
        print(f"Strength : {strength}")

    # ------------------------------
    # Generate Multiple Passwords
    # ------------------------------

    elif choice == "3":

        try:

            count = int(input("\nHow many passwords? "))
            length = int(input("Password length: "))

            if count <= 0 or length < 4:
                print("Invalid input.")
                continue

            print("\nGenerated Passwords\n")

            for i in range(count):

                password = generate_password(length)

                score, strength = check_password_strength(password)

                print(f"{i+1}. {password} ({strength})")

                save_password(password, strength)

        except ValueError:
            print("Please enter valid numbers.")

    # ------------------------------
    # View History
    # ------------------------------

    elif choice == "4":

        view_history()

    # ------------------------------
    # Exit
    # ------------------------------

    elif choice == "5":

        print("\nThank you for using Enterprise Password Generator!")

        break

    else:

        print("\nInvalid choice. Please try again.")