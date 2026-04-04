def validate_data(ui_data, expected_data):
    for ui, exp in zip(ui_data, expected_data):
        if ui == exp:
            print(ui, "→ PASS")
        else:
            print("UI:", ui, "| Expected:", exp, "→ FAIL")


# Sample data
ui_list = ["Login", "Dashboard", "Profile"]
expected_list = ["Login", "Dashboard", "Logout"]

validate_data(ui_list, expected_list)