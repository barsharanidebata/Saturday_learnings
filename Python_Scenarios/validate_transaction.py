transactions = ["Success", "Fail", "Pending", "Success", "Fail", "Success"]

success = 0
fail = 0
pending = 0

# Loop through transactions
for t in transactions:
    if t == "Success":
        success += 1
    elif t == "Fail":
        fail += 1
    elif t == "Pending":
        pending += 1

# Print counts
print("Success:", success)
print("Fail:", fail)
print("Pending:", pending)