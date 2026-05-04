#very common in real work like test data handling, logs, reports, API validation, etc.
# "r" → read
# "w" → write (overwrite)
# "a" → append
# "r+" → read + write


# with open("sample.txt", "r") as file:
#     content = file.read()
#     print(content)



import json

with open("data.json", "r") as file:
    data = json.load(file)

print(data)
print(data["name"])

# Add new record
data.append({"name": "Bob", "age": 30})

with open("data.json", "w") as file:
    json.dump(data, file, indent=4)

print("Data appended!")
