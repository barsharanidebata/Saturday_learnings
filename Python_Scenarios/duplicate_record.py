dataset = [1, 2, 3, 2, 4, 5, 3]

seen = []
duplicates = []

# Loop through dataset
for item in dataset:
    if item in seen:
        if item not in duplicates:
            duplicates.append(item)
    else:
        seen.append(item)

# Print duplicates
print("Duplicate Records:")
for d in duplicates:
    print(d)