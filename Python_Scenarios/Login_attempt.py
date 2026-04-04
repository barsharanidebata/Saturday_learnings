def validate_login_attempts(attempts):
    failure_count = 0

    # Loop through each attempt
    for attempt in attempts:
        if attempt == "fail":
            failure_count += 1
            print("Login Failed")

            # Stop after 3 failures
            if failure_count == 3:
                print("Account Locked (3 failed attempts)")
                break
        else:
            print("Login Successful")
            break


# Sample data
login_attempts = ["fail", "fail", "success"]

validate_login_attempts(login_attempts)