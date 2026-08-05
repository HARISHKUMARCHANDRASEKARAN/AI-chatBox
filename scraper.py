import requests
import json
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("div", class_="quote")

quotes_data = []

for quote in quotes:

    quote_text = quote.find("span", class_="text").get_text()

    author = quote.find("small", class_="author").get_text()

    quotes_data.append({
        "quote": quote_text,
        "author": author
    })


with open("quotes.json", "w", encoding="utf-8") as file:
    json.dump(quotes_data, file, indent=4, ensure_ascii=False)


print("Data saved successfully!")