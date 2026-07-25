# Web Scrapers Suite

A modular, robust Web Scraping Suite built in Python, showcasing two distinct scraping paradigms: dynamic headless browser automation via **Playwright** and fast, lightweight static HTML parsing via **BeautifulSoup4 & Requests**.

---

## 🏗️ Architectural Blueprint & System Boundaries

The repository is structured around clear component separation and clean data pipelines to ensure scalability, maintainability, and resilience against anti-scraping mechanisms.

```
                              ┌────────────────────────┐
                              │    Execution Entry     │
                              │ (CLI / Runner Scripts) │
                              └───────────┬────────────┘
                                          │
                   ┌──────────────────────┴──────────────────────┐
                   │                                             │
                   ▼                                             ▼
       ┌───────────────────────┐                     ┌───────────────────────┐
       │   Amazon Scraper      │                     │ Books to Scrape       │
       │   (Dynamic Rendering) │                     │ (Static Parsing)      │
       └───────────┬───────────┘                     └───────────┬───────────┘
                   │                                             │
       ┌───────────▼───────────┐                     ┌───────────▼───────────┐
       │ Playwright Engine     │                     │ Requests HTTP Client  │
       │ - Headless Chromium   │                     │ - Session Management  │
       │ - User-Agent Stealth  │                     │ - Retries / Headers   │
       │ - DOM Wait/Selectors  │                     │                       │
       └───────────┬───────────┘                     └───────────┬───────────┘
                   │                                             │
                   └──────────────────────┬──────────────────────┘
                                          │
                                          ▼
                               ┌─────────────────────┐
                               │ Data Pipeline       │
                               │ - Schema Validation │
                               │ - Clean & Transform │
                               └──────────┬──────────┘
                                          │
                                          ▼
                               ┌─────────────────────┐
                               │ Output Storage      │
                               │ (JSON / CSV / SQL)  │
                               └─────────────────────┘
```

### Component Breakdown
1. **Engine Layer (`scrapers/`)**: Encapsulates target-specific fetching logic. Separates dynamic JS execution from static HTTP requesting.
2. **Parser & Pipeline Layer (`utils/` / Data Normalizer)**: Standardizes extracted raw text, handles missing fields, strips currency symbols, and transforms raw dynamic/static extracts into unified dictionaries.
3. **Storage/Exporter Layer**: Handles clean serialization to structured JSON or CSV file formats.

---

## 🛠️ Scraper Modules Overview

| Module | Target Site | Tech Stack | Type | Key Features |
| :--- | :--- | :--- | :--- | :--- |
| **Amazon Scraper** | Amazon Product Pages | Playwright (Chromium) | Dynamic / JS-heavy | Async navigation, anti-bot header management, dynamic selector wait states, pagination/search handling. |
| **Books Scraper** | `books.toscrape.com` | BeautifulSoup4 & Requests | Static HTML | High-throughput parsing, automatic multi-page traversal, structured CSS selection, light footprint. |

---

## 📁 Directory Structure

```
scrapers-suite/
│
├── scrapers/
│   ├── __init__.py
│   ├── amazon_scraper.py      # Playwright dynamic scraper for Amazon product data
│   └── books_scraper.py       # BS4 + Requests static scraper for Books to Scrape
│
├── data/                      # Standardized output directory (JSON/CSV)
│   ├── amazon_products.json
│   └── books_catalog.csv
│
├── utils/                     # Shared helper functions
│   ├── __init__.py
│   ├── cleaner.py             # String cleaning, currency parsing, and data normalization
│   └── exporter.py            # Utility functions for exporting to JSON/CSV
│
├── main.py                    # Unified CLI orchestration script
├── requirements.txt           # Python dependencies
└── README.md                  # System documentation
```

---

## ⚙️ Installation & Setup

### 1. Prerequisites
- **Python 3.9+** installed on your system.

### 2. Clone Repository & Setup Virtual Environment
```bash
git clone https://github.com/your-username/scrapers-suite.git
cd scrapers-suite

python -m venv venv
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scriptsctivate
```

### 3. Install Dependencies & Playwright Browsers
```bash
pip install -r requirements.txt
playwright install chromium
```

---

## 🚀 Execution & Usage

### Running via Main CLI Orchestrator
You can invoke individual scrapers or run all pipelines via `main.py`:

```bash
# Scrape Books to Scrape (BS4)
python main.py --target books

# Scrape Amazon Products (Playwright) with a search query
python main.py --target amazon --query "wireless headphones" --pages 2

# Run all scrapers sequentially
python main.py --target all
```

### Running Scraper Scripts Directly

#### 1. Books Scraper (BS4 & Requests)
```bash
python scrapers/books_scraper.py
```
* **Extracted Schema**: Title, Price, Rating (1-5 scale), Availability Status, Product URL, Image URL.
* **Output**: Saved automatically to `data/books_catalog.csv`.

#### 2. Amazon Product Scraper (Playwright)
```bash
python scrapers/amazon_scraper.py --keyword "gaming mouse"
```
* **Extracted Schema**: Title, Price, ASIN, Rating, Review Count, Product URL, Image URL, Prime Availability.
* **Output**: Saved automatically to `data/amazon_products.json`.

---

## 🔄 Data Flow & Schema Normalization

### Data Pipeline Steps
1. **Fetch**: Network request issued via HTTP session (`requests`) or Headless Browser Instance (`playwright`).
2. **Parse**:
   - `books.toscrape.com`: Parsed via BeautifulSoup `lxml` trees using strict CSS selectors (`article.product_pod`).
   - `Amazon`: DOM queried post-hydration using robust fallback selectors (handling standard Amazon layout variances).
3. **Clean & Validate**:
   - Strips whitespace and invisible Unicode characters.
   - Converts price strings (e.g., `"$29.99"`, `"£51.77"`) into float numeric types (`29.99`, `51.77`).
   - Maps textual rating classes (e.g., `"Four"`) into integers (`4`).
4. **Export**: Dumped into structured storage with UTF-8 encoding.

---

## 🛡️ Best Practices & Design Patterns

* **User-Agent & Header Rotation**: Prevents basic blocking on static endpoints.
* **Explicit Wait Strategies**: Playwright uses state-driven wait conditions (`wait_for_selector`) instead of arbitrary hardcoded sleeps (`time.sleep`).
* **Graceful Degradation**: Try/except blocks around non-critical DOM fields (e.g., missing ratings or out-of-stock items) ensure a single broken element does not fail the whole batch.
* **Politeness & Rate Limiting**: Embedded delays (`time.sleep` / `page.wait_for_timeout`) to respect target server workloads.

---

## 📜 Ethical Considerations & Disclaimer

This project is created strictly for educational and demonstration purposes.
- Ensure compliance with local laws and the target website's `robots.txt` and Terms of Service (ToS).
- Rate limits should be applied to minimize traffic impact on target websites.
