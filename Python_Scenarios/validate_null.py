def validate_inputs(inputs):
    for value in inputs:
        # Check null / empty / spaces
        if value is None or value.strip() == "":
            print(value, "→ FAIL")
        else:
            print(value, "→ PASS")


# Sample data
input_list = ["John", "", "   ", None, "Alice"]

validate_inputs(input_list)