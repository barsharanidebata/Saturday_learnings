def validate_max_length(inputs, max_length):
    valid_inputs = []
    invalid_inputs = []

    # Loop through each input
    for value in inputs:
        # Check length condition
        if len(value) <= max_length:
            valid_inputs.append(value)
        else:
            invalid_inputs.append(value)

    # Print results
    print("Valid Inputs:")
    for v in valid_inputs:
        print(v, " PASS")

    print("\n Invalid Inputs:")
    for v in invalid_inputs:
        print(v, " FAIL")


# Sample data
input_values = [
    "Barsharani",
    "Asha",
    "Alexa",
    "Siri",
    "Saan"
]

# Max length = 8
validate_max_length(input_values, 8)