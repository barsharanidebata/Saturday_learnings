# Sample JSON data (list of records)
records = [
    {"id": 1, "name": "John", "email": "john@test.com"},
    {"id": 2, "name": "Alice"},  # missing email
    {"id": 3, "email": "bob@test.com"},  # missing name
]

required_fields = ["id", "name", "email"]

# Loop through records
for rec in records:
    for field in required_fields:
        if field not in rec:
            print("Record:", rec, "→ Missing:", field)