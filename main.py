import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin
import time
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


web_url = "https://books.toscrape.com/"
all_books = []

rating_words = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}

session = requests.session()
session.mount("https/", HTTPAdapter(
    max_retries=Retry(total=3, backoff_factor=2, status_forcelist=[500,503, 504])
))


while web_url:
    try:
        response = session.get(web_url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as error:
        print("Could not fetch", web_url, "-", error)
        break

    response.raise_for_status()
    response.encoding = "utf-8"
    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.find_all("article", class_="product_pod"):

            title = book.find("h3").find("a")["title"]

            price = book.find("p", class_="price_color").text.strip()

            rating = rating_words[book.find("p", class_="star-rating")["class"][1]]

            availability = book.find("p", class_="instock availability").text.strip()

            book_url = urljoin(response.url, book.find("h3").find("a")["href"])

            book_data = {
                "title": title,
                "price": price,
                "rating": rating,
                "availability": availability,
                "url": book_url
            }

            all_books.append(book_data)
    print(f"Scraped: {len(all_books)} books")

    next_link = soup.select_one("li.next a")
    web_url = urljoin(web_url, next_link["href"]) if next_link else None
    time.sleep(1)   # one request per second


# Save after collecting all books
with open("books.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=all_books[0].keys())
    writer.writeheader()
    writer.writerows(all_books)


