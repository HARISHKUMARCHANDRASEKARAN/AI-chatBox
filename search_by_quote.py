import json

with open("quotes.json", "r", encoding="utf-8") as file:
    quotes = json.load(file)

keyword = input("Enter a word from the quote: ")

found = False

for item in quotes:

    if keyword.lower() in item["quote"].lower():

        print("Author:", item["author"])
        print("Quote :", item["quote"])
        print("-------------------")

        found = True

if not found:
    print("No matching quote found.")
    