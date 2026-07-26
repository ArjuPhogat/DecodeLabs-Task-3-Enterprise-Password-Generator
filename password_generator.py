import secrets
import string


def generate_password(length, uppercase=True, lowercase=True,
                      numbers=True, symbols=True):
    """
    Generates a secure password based on the user's preferences.
    """

    character_pool = ""

    if uppercase:
        character_pool += string.ascii_uppercase

    if lowercase:
        character_pool += string.ascii_lowercase

    if numbers:
        character_pool += string.digits

    if symbols:
        character_pool += string.punctuation

    if not character_pool:
        raise ValueError("Please select at least one character type.")

    password = []

    if uppercase:
        password.append(secrets.choice(string.ascii_uppercase))

    if lowercase:
        password.append(secrets.choice(string.ascii_lowercase))

    if numbers:
        password.append(secrets.choice(string.digits))

    if symbols:
        password.append(secrets.choice(string.punctuation))

    while len(password) < length:
        password.append(secrets.choice(character_pool))

    secrets.SystemRandom().shuffle(password)

    return "".join(password)