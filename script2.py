import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

rating = input("Введіть рейтинг (One, Two, Three, Four, Five): ")

books = soup.find_all("article", class_="product_pod")

found = []

for book in books:
    stars = book.find("p", class_="star-rating")
    if rating in stars["class"]:
        title = book.h3.a["title"]
        found.append(title)

print(f"\nКниги з рейтингом {rating}:")
for book in found:
    print("-", book)

print(f"\nКількість знайдених книг: {len(found)}")