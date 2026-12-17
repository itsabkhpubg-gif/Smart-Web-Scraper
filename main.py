
from scraper import scrape_books
from cleaner import clean_books
from exporter import export_data


def main():

    print("=" * 45)
    print("       SMART WEB SCRAPER")
    print("=" * 45)

    # Step 1: Scrape website data
    books = scrape_books()

    if not books:
        print("No data found. Please try again.")
        return

    # Step 2: Clean collected data
    cleaned_data = clean_books(books)

    # Step 3: Export cleaned data
    export_data(cleaned_data)

    # Step 4: Display summary
    print("\n" + "=" * 45)
    print("       SCRAPING COMPLETED")
    print("=" * 45)

    print("Total Books:", len(cleaned_data))
    print("CSV File: data/cleaned_data.csv")
    print("Excel File: data/cleaned_data.xlsx")

    print("\nThank you for using Smart Web Scraper!")


if __name__ == "__main__":
    main()
