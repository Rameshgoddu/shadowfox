import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

quotes = soup.find_all("span", class_="text")

print("Quotes from Website:")
print("-" * 50)

for i, quote in enumerate(quotes, start=1):
     print(f"{i}. {quote.text}")