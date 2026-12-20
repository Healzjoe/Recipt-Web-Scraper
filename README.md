# Recipe Web Scraper

A Python web scraping project that collects book information from [Books to Scrape](https://books.toscrape.com/) and exports the results into a CSV file.

## Project Overview

This project automates the extraction of book information from a practice e-commerce website. It navigates through multiple pages, collects book details, and saves the extracted data in a structured CSV file.

## Screenshot

The screenshot below shows the scraper running in PyCharm and the extracted book data exported into Excel.

![Recipe Web Scraper Output](screenshots/web scraping.png)


## Features

- Extracts book titles and prices.
- Retrieves star ratings.
- Checks book availability.
- Collects complete book URLs.
- Automatically navigates through multiple pages.
- Uses request retries to handle temporary server errors.
- Includes request timeouts.
- Adds a delay between requests.
- Displays scraping progress in the terminal.
- Exports collected data into a CSV file.

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- CSV
- urllib.parse
- HTTPAdapter and Retry

## Data Collected

| Field | Description |
|---|---|
| Title | Book title |
| Price | Book price |
| Rating | Star rating (1–5) |
| Availability | Stock status |
| URL | Complete book URL |

## Installation and Usage

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Navigate into the project folder

```bash
cd Recipt-Web-Scraper
```

### 3. Install dependencies

```bash
pip install requests beautifulsoup4
```

### 4. Run the scraper

```bash
python main.py
```

The extracted information will be saved in `books.csv`.

## Project Outcome

The scraper is designed to collect 1,000 books across 50 pages, with 20 books per page.

The results are exported into a CSV file for easy viewing and further data analysis.

## What I Learned

- Making HTTP requests with Python.
- Parsing HTML using BeautifulSoup.
- Finding elements using HTML tags and CSS classes.
- Extracting text and HTML attributes.
- Working with dictionaries and lists.
- Handling pagination.
- Implementing retry logic and request timeouts.
- Cleaning and exporting scraped data to CSV.

## Disclaimer

This project was created for educational purposes using [Books to Scrape](https://books.toscrape.com/), a website designed for practicing web scraping.

## Author

Joseph Eneji