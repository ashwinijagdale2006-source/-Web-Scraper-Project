
# Web Scraper for Headlines & Quotes

## Project Description
This project is a Python-based web scraper that collects quotes, author names, and tags from a practice website using Requests and BeautifulSoup.

## Website Used
https://quotes.toscrape.com/

This website is designed for practising web scraping and is suitable for this learning project.

## Technologies Used
- Python
- Requests
- BeautifulSoup
- JSON
- HTML

## Features
- Fetches data from a website.
- Extracts quotes and author names.
- Collects tags associated with each quote.
- Scrapes multiple pages automatically.
- Saves collected data in JSON format.
- Saves collected data in TXT format.
- Displays a summary of collected data.

## Project Files
- scraper.py - Main Python program.
- quotes.json - Collected data in JSON format.
- quotes.txt - Collected data in readable text format.

## How to Run
1. Install Python.
2. Install required libraries:
   pip install requests beautifulsoup4
3. Run the program:
   python scraper.py

## Scraping Rules
- Used a practice website that allows scraping.
- Used request timeout to handle slow responses.
- Added a one-second delay between page requests.
- Did not collect personal information.
- Handled request errors.

## Expected Output
- Total number of quotes collected.
- Most quoted author.
- Most common tag.
- Quotes saved in JSON and TXT files.

## Conclusion
This project helped me understand web scraping, HTTP requests, HTML parsing, data extraction, and saving data using Python.
