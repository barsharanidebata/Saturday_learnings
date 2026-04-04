def validate_usernames(usernames):
    seen = []
    duplicates = []

    for user in usernames:
        if user in seen:
            duplicates.append(user)
        else:
            seen.append(user)

    # Print duplicate usernames
    print("Duplicate Usernames:")
    for d in duplicates:
        print(d)


# Sample data
users = ["john", "alice", "john", "bob", "alice"]

validate_usernames(users)