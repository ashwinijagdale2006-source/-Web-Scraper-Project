import json
from collections import Counter
import time
import requests
from bs4 import BeautifulSoup

BASE = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Student Web Scraper)"
}


def scrape():
    url = BASE + "/"
    quotes = []

    while url:
        try:
            response = requests.get(
                url,
                headers=HEADERS,
                timeout=10
            )

            response.raise_for_status()

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            print("Scraping:", url)

            for q in soup.select("div.quote"):

                text_element = q.select_one("span.text")
                author_element = q.select_one("small.author")

                if text_element and author_element:
                    quote_data = {
                        "text": text_element.get_text(strip=True),
                        "author": author_element.get_text(strip=True),
                        "tags": [
                            tag.get_text(strip=True)
                            for tag in q.select("a.tag")
                        ]
                    }

                    quotes.append(quote_data)

            next_link = soup.select_one("li.next a")

            if next_link:
                url = BASE + next_link["href"]
            else:
                url = None

            time.sleep(1)

        except requests.RequestException as e:
            print("Error fetching website:", e)
            break

    return quotes

if __name__ == "__main__":

    data = scrape()

    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=2,
            ensure_ascii=False
        )

    print("\nTotal quotes saved:", len(data))
    print("JSON file created successfully!")
    
    with open("quotes.txt", "w", encoding="utf-8") as f:

        for index, quote in enumerate(data, start=1):

            f.write(f"Quote {index}\n")
            f.write(f"Text: {quote['text']}\n")
            f.write(f"Author: {quote['author']}\n")
            f.write(f"Tags: {', '.join(quote['tags'])}\n")
            f.write("-" * 50 + "\n\n")

    print("TXT file created successfully!")
    
    print("\n===== SCRAPING SUMMARY =====")

    print("Total quotes collected:", len(data))

    if data:
        author_counts = Counter(
            quote["author"] for quote in data
        )

        tag_counts = Counter(
            tag
            for quote in data
            for tag in quote["tags"]
        )

        print("Most quoted author:", author_counts.most_common(1)[0][0])

        if tag_counts:
            print("Most common tag:", tag_counts.most_common(1)[0][0])
        else:
            print("No tags found.")

    else:
        print("No quotes collected.")


