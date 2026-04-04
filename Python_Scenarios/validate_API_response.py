responses = [200, 400, 500, 200, 404, 500]

# Loop through responses
for code in responses:
    if code == 200:
        print(code, "→ PASS (Success)")
    elif code in [400, 404, 500]:
        print(code, "→ FAIL (Error)")
    else:
        print(code, "→ UNKNOWN")