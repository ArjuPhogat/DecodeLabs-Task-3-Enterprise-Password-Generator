from datetime import datetime

FILE_NAME = "history.txt"


def save_password(password, strength):
    """
    Saves the generated password with
    timestamp and strength.
    """

    with open(FILE_NAME, "a") as file:
        file.write("=" * 50 + "\n")
        file.write(f"Date & Time : {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        file.write(f"Password    : {password}\n")
        file.write(f"Strength    : {strength}\n")
        file.write("=" * 50 + "\n\n")


def view_history():
    """
    Displays all previously generated passwords.
    """

    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()

            if not data.strip():
                print("\nNo password history found.\n")
            else:
                print("\n========== Password History ==========\n")
                print(data)

    except FileNotFoundError:
        print("\nHistory file not found.\n")