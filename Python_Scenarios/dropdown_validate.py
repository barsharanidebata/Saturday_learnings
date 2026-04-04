def validate_dropdown(selected_values, allowed_values):
    for value in selected_values:
        if value in allowed_values:
            print(value, "PASS")
        else:
            print(value, "FAIL")


allowed_list = ["India", "USA", "UK", "Canada"]
selected_list = ["India", "Germany", "USA", "France","India"]

validate_dropdown(selected_list, allowed_list)