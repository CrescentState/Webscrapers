# Web Scraper Collection 🕷️

A repository containing Python-based web scrapers demonstrating different strategies for data extraction: headless browser automation for dynamic pages and lightweight static HTML parsing.

---

## 📌 Project Overview

This project showcases two distinct web scraping approaches:

1. **Amazon Product Scraper (`webscraping_playwright.py`)**  
   * **Tool:** [Playwright](https://playwright.dev/python/)
   * **Target:** Amazon
   * **Purpose:** Handles JavaScript-heavy dynamic rendering and browser-like user interactions to extract product information.

2. **Books to Scrape (`webscraping.py`)**  
   * **Tools:** [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) & [Requests](https://requests.readthedocs.io/)
   * **Target:** [Books to Scrape](https://books.toscrape.com/)
   * **Purpose:** Performs lightweight and fast HTTP requests to parse static HTML data.

---

## 📁 Repository Structure

```text
WEB SCRAPER/
├── webscraping_playwright.py   # Amazon product scraper using Playwright
├── webscraping.py              # Books to Scrape script using BS4 + Requests
├── test_example.py             # Test suite
├── pyproject.toml              # Project dependencies & tool configurations
├── uv.lock                     # Lockfile for reproducible environment setup
├── .python-version             # Python version specification
└── README.md                   # Project documentation
```

---

## 🛠️ Prerequisites & Setup

This project uses `uv` (or standard `pip`) for dependency management.

### 1. Clone the Repository
```bash
git clone <repository-url>
cd WEB SCRAPER
```

### 2. Set Up Virtual Environment & Install Dependencies

Using **uv**:
```bash
uv sync
```

Or using standard **pip**:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install playwright beautifulsoup4 requests pytest
```

### 3. Install Playwright Browsers
Since Playwright requires browser binaries to execute:
```bash
playwright install
```

---

## 🚀 Running the Scrapers

### Run the Books Scraper (BS4 + Requests)
```bash
python webscraping.py
```

### Run the Amazon Scraper (Playwright)
```bash
python webscraping_playwright.py
```

### Run Tests
```bash
pytest test_example.py
```

---

## ⚖️ Disclaimer & Ethics

* **Educational Purpose Only:** These scripts were created for learning web scraping patterns and browser automation techniques.
* **Terms of Service:** Ensure you comply with the `robots.txt` file and Terms of Service of any target website before scraping.