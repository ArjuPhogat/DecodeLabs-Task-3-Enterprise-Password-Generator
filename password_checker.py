import string


def check_password_strength(password):
    """
    Evaluates the strength of a password.
    Returns:
        score (int)
        strength (str)
    """

    score = 0

    if len(password) >= 8:
        score += 1

    if len(password) >= 12:
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(char in string.punctuation for char in password):
        score += 1

    if score <= 2:
        strength = "Weak"

    elif score <= 4:
        strength = "Medium"

    elif score == 5:
        strength = "Strong"

    else:
        strength = "Very Strong"

    return score, strength