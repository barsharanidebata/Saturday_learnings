def validate_password(password):
    has_upper = False
    has_digit = False
    min_length = 6   # you can change this

    # Loop through each character
    for ch in password:
        if ch.isupper():
            has_upper = True
        if ch.isdigit():
            has_digit = True

    # Final validation
    if len(password) >= min_length and has_upper and has_digit:
        print(password, "→ PASS")
    else:
        print(password, "→ FAIL")


# Sample passwords
passwords = ["abc123", "Abc123", "ABC", "abc", "A1b2c3"]

for pwd in passwords:
    validate_password(pwd)