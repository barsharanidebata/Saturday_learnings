def validate_mandatory_fields(records):
    valid_records = []
    invalid_records = []

    # Loop through each record
    for record in records:
        name = record.get("Name")
        email = record.get("Email")
        phone = record.get("Phone")

        # Check condition
        if name and email and phone:
            valid_records.append(record)
        else:
            invalid_records.append(record)

    # Print results
    print("Valid Records:")
    for r in valid_records:
        print(r, "PASS")

    print("\n Invalid Records:")
    for r in invalid_records:
        print(r, "FAIL")


# Sample data (real-time form data)
form_data = [
    {"Name": "John", "Email": "john@test.com", "Phone": "1234567890"},
    {"Name": "Alice", "Email": "", "Phone": "9876543210"},
    {"Name": "", "Email": "bob@test.com", "Phone": "1112223333"},
    {"Name": "David", "Email": "david@test.com", "Phone": "9998887777"},
]

validate_mandatory_fields(form_data)