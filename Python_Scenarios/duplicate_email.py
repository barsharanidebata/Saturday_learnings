def validate_duplicate_emails(email_list):
    duplicates = []
    unique = []

    # Loop through each email
    for i in range(len(email_list)):
        count = 0

        # Count how many times the email appears
        for j in range(len(email_list)):
            if email_list[i] == email_list[j]:
                count += 1

        # Check condition
        if count > 1:
            if email_list[i] not in duplicates:
                duplicates.append(email_list[i])
        else:
            unique.append(email_list[i])

    # Print results
    print("Duplicate Emails:")
    for email in duplicates:
        print(email, "FAIL")

    print("\nUnique Emails:")
    for email in unique:
        print(email, "PASS")

# Sample input
emails = [
    "a@test.com",
    "b@test.com",
    "a@test.com",
    "c@test.com",
    "b@test.com"
]

validate_duplicate_emails(emails)


