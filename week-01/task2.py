def validate_password(password: str) -> tuple[bool, list[str]]:
    errors: list[str] = []

    if len(password)<8:
        errors.append("Must be at least 8 characters long")
    if not any(ch.isupper() for ch in password):
        errors.append("Must contain at least 1 uppercase letter")
    if not any(ch.isdigit() for ch in password):
        errors.append("Must contain at least 1 digit")
    if not any(not ch.isalnum() and not ch.isspace() for ch in password):
        errors.append("Must contain at least 1 special character")
    if any(ch.isspace() for ch in password):
        errors.append("Must not contain spaces")
    return len(errors)==0, errors

while True:
    pwd = input("Enter a new password: ")
    is_valid, missing = validate_password(pwd)
    if is_valid:
        print("Password accepted!")
        break
    print("Invalid password. Missing requirements:")
    for rule in missing:
        print(f" -{rule}")
