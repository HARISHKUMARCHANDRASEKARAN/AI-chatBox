import json

# Read JSON file
with open("quotes.json", "r", encoding="utf-8") as file:
    quotes = json.load(file)

author_name = input("Enter author name: ")

found = False

for item in quotes:
    if item["author"].lower() == author_name.lower():
        print(item["quote"])
        found = True

if not found:
    print("No quotes found.")