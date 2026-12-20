# Smart Web Scraper
### Automated Web Data Extraction, Cleaning & Export System

A Python-powered web scraping solution designed to automate data collection, eliminate duplicate records, standardize information, and export structured datasets into CSV and Excel formats.

---

## Project Overview

**Smart Web Scraper** is an automated data extraction and processing application developed using Python.

The system collects book information from [Books to Scrape](https://books.toscrape.com/), navigates through all available pages, extracts relevant product details, and processes the collected information into a clean, structured dataset.

It reduces manual data collection efforts and provides organized output files ready for further analysis.

## Key Features

- **Automated Data Extraction:** Collects book information directly from the target website.
- **Multi-Page Scraping:** Automatically navigates through all 50 available pages.
- **Structured Data Collection:** Extracts book titles, prices, ratings, and availability.
- **Automatic Pagination:** Detects and follows the next-page links.
- **Request Reliability:** Implements request timeouts and automatic retries for selected HTTP errors.
- **Data Cleaning:** Standardizes extracted values and removes unnecessary characters.
- **Duplicate Detection:** Identifies and removes duplicate book titles.
- **Data Validation:** Checks for missing values in the processed dataset.
- **Multiple Export Formats:** Generates CSV and Excel files automatically.

## Technologies & Tools

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Requests | Website communication |
| BeautifulSoup | HTML parsing and data extraction |
| Pandas | Data cleaning and processing |
| OpenPyXL | Excel file generation |

## System Workflow

```text
Target Website
      |
      v
Web Scraping
      |
      v
Data Extraction
      |
      v
Data Cleaning
      |
      v
Duplicate Removal
      |
      v
Data Validation
      |
      v
CSV & Excel Export
```

## Project Structure

```text
Smart_Web_Scraper/
│
├── main.py                 # Main application entry point
├── scraper.py              # Website scraping and extraction
├── cleaner.py              # Data cleaning and validation
├── exporter.py             # CSV and Excel export
│
├── data/
│   ├── cleaned_data.csv    # Cleaned CSV dataset
│   └── cleaned_data.xlsx   # Cleaned Excel dataset
│
└── README.md               # Project documentation
```

## Installation & Setup

### 1. Clone or Download the Project

Download the project files to your computer.

### 2. Open the Project Directory

Open the project folder in Visual Studio Code.

### 3. Create a Virtual Environment (Recommended)

```bash
py -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate
```

### 4. Install Dependencies

Install all required Python packages using:

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
py main.py
```

The application automatically scrapes, cleans, validates, and exports the collected data into CSV and Excel formats.

## Project Execution Results

The following results were recorded during a successful execution:

| Performance Metric | Result |
|---|---:|
| Total pages processed | 50 |
| Total records extracted | 1,000 |
| Duplicate records identified | 1 |
| Duplicate records removed | 1 |
| Final cleaned records | 999 |
| Missing values | 0 |
| Export operations | Successful |

## Generated Output Files

The application automatically creates the following files inside the `data/` directory:

**1. CSV Dataset**

`data/cleaned_data.csv`

Suitable for data analysis, database imports, and other data-processing applications.

**2. Excel Dataset**

`data/cleaned_data.xlsx`

Suitable for reviewing, filtering, sorting, and analyzing collected records in Microsoft Excel.

## Data Fields

The final dataset contains the following columns:

| Field | Description |
|---|---|
| Title | Book title |
| Price | Book price |
| Rating | Numerical rating from 1 to 5 |
| Availability | Stock availability information |

## Target Website

**Books to Scrape**

https://books.toscrape.com/

A practice website intended for learning and testing web scraping techniques.

## Important Notes

- This project was developed for educational and portfolio demonstration purposes.
- The scraper is configured for the Books to Scrape website.
- Website structure changes may require updates to the extraction logic.
- Always obtain permission and respect website terms and applicable scraping policies when adapting the project to other websites.

## Project Summary

Smart Web Scraper demonstrates a complete Python data extraction workflow, from automated website navigation to structured data processing and file generation.

It showcases practical skills in web scraping, HTML parsing, data cleaning, validation, error handling, and automated reporting.

---
**Author name:** Muhammad Abubakar
**Project:** Smart Web Scraper  
**Category:** Python Development | Web Scraping | Data Extraction  
**Output:** CSV & Excel  
**Status:** Successfully Executed