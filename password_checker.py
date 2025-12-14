def is_strong_password(password: str) -> bool:
    """
    Checks whether a password is strong.
    Rules:
    - At least 8 characters
    - Contains a digit
    """
    if len(password) < 8:
        return False

    return any(char.isdigit() for char in password)
