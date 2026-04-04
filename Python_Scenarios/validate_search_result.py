results = [
    "Python tutorial",
    "Learn Java",
    "Python automation",
    "Selenium guide"
]

keyword = "Python"

# Loop through results
for r in results:
    if keyword.lower() in r.lower():
        print(r, "→ PASS")
    else:
        print(r, "→ FAIL")