def validate_data(expected, actual):
    for i in range(len(expected)):
        if expected[i] == actual[i]:
            print(expected[i], "==", actual[i], "→ PASS")
        else:
            print(expected[i], "!=", actual[i], "→ FAIL")


# Sample data
expected_data = ["Login", "Dashboard", "Logout"]
actual_data = ["Login", "Dashboard", "Profile"]

validate_data(expected_data, actual_data)