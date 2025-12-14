def is_valid_username(username: str) -> bool:
    """
    Valid username rules:
    - At least 3 characters
    - Only letters and numbers
    """
    if len(username) < 3:
        return False

    return username.isalnum()
