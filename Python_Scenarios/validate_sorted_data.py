def validate_sorted(data):
    is_sorted = True

    # Loop through list
    for i in range(len(data) - 1):
        if data[i] > data[i + 1]:
            is_sorted = False
            break

    # Print result
    if is_sorted:
        print("List is Sorted → PASS")
    else:
        print("List is NOT Sorted → FAIL")


# Sample data
nums = [1, 2, 3, 4, 5]
validate_sorted(nums)