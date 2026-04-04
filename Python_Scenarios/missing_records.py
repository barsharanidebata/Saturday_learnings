def validate_missing_records(expected, actual):
    for item in expected:
        if item not in actual:
            print(item, "→ MISSING")


# Sample data
expected_ids = [1, 2, 3, 4, 5]
actual_ids = [1, 2, 4]

validate_missing_records(expected_ids, actual_ids)