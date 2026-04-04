def validate_emails(email_list):
    for email in email_list:
        # Check basic email format
        if "@" in email and "." in email:
            print(email, "→ PASS")
        else:
            print(email, "→ FAIL")


# Sample data
emails = [
    "user1@test.com",
    "user2test.com",
    "user3@test",
    "user4@gmail.com",
    "user5@.com"
]

validate_emails(emails)