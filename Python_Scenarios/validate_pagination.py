# Sample paginated data (each list = one page)
pages = [
    [1, 2, 3],
    [4, 5, 6],
    [6, 7, 8]   # duplicate 6 here
]

all_records = []
duplicates = []

# Loop through pages
for page in pages:
    for record in page:
        # Check duplicate
        if record in all_records:
            duplicates.append(record)
        else:
            all_records.append(record)

# Check missing records (assuming expected sequence 1 to 8)
expected = list(range(1, 9))
missing = []

for num in expected:
    if num not in all_records:
        missing.append(num)

# Output
print("All Records:", all_records)
print("Duplicate Records:", duplicates)
print("Missing Records:", missing)