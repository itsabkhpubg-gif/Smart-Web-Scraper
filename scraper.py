
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
import time

BASE_URL = "https://books.toscrape.com/"


def scrape_books():

    print("Starting Web Scraping...")

    books_data = []
    current_url = BASE_URL
    page_number = 1

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    # Create session with automatic retry
    session = requests.Session()

    retry_strategy = Retry(
        total=3,
        backoff_factor=2,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )

    adapter = HTTPAdapter(
        max_retries=retry_strategy
    )

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    while current_url:

        print(f"Scraping Page {page_number}...")

        try:

            response = session.get(
                current_url,
                headers=headers,
                timeout=40
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            books = soup.find_all(
                "article",
                class_="product_pod"
            )

            if not books:
                print("No books found on this page.")
                break

            for book in books:

                title = book.h3.a["title"]

                price = book.find(
                    "p",
                    class_="price_color"
                ).text

                rating = book.p["class"][1]

                availability = book.find(
                    "p",
                    class_="instock availability"
                ).text.strip()

                books_data.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating,
                    "Availability": availability
                })

            # Find next page
            next_page = soup.find(
                "li",
                class_="next"
            )

            if next_page:

                next_link = next_page.a["href"]

                current_url = urljoin(
                    current_url,
                    next_link
                )

                page_number += 1

                time.sleep(1)

            else:
                current_url = None

        except requests.RequestException as error:

            print("Website connection error:", error)
            print("Stopping scraper safely.")

            break

    session.close()

    print("\nScraping Completed!")
    print("Total Pages Scraped:", page_number)
    print("Total Books Collected:", len(books_data))

    return books_data
