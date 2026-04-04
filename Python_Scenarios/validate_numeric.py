def validate_range(numbers):
    for num in numbers:
        if 1 <= num <= 100:
            print(num, "→ PASS")
        else:
            print(num, "→ FAIL")


# Sample data
nums = [10, 0, 50, 150, 100, -5]

validate_range(nums)