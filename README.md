# Book Price Tracker

A Python command-line application that collects book information from [Books to Scrape](https://books.toscrape.com), converts GBP prices to LKR using [exchange-rate API](https://www.exchangerate-api.com/) data, and lets users manage book records.

## Features

- Scrape book titles, prices and availability from two website pages.
- Convert GBP prices to LKR using the ExchangeRate-API endpoint.
- Add, view, search, update and delete books in the inventory.
- Save and load data using JSON files.
- Export a summary report to an Excel (`.xlsx`) file, including the total number of books, cheapest book, most expensive book and average price.

## Requirements

- Python 3.10 or newer
- `requests`
- `beautifulsoup4`
- `openpyxl`

## Setup

Open a terminal in the project folder and create a virtual environment:

```bash
uv venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
uv pip install -r requirements.txt
```

You can also use regular pip:

```bash
python -m pip install -r requirements.txt
```

## How to run

Run the application's entry-point file from the project root. For example:

```bash
python main.py
```

Choose an option from the terminal menu and follow the prompts. An internet connection is required for web scraping and live currency conversion.

## Sample terminal output

```text
================================================
              BOOK TRACKER
       BOOK PRICE MANAGEMENT SYSTEM
================================================

MAIN MENU
------------------------------------------------
  1. View Scraped Books
  2. View All Books
  3. Search Books
  4. Generate Scrape Books
  5. Add Book
  6. Update Book
  7. Delete Book
  8. Export Summary Report
  9. Exit
------------------------------------------------

Select an option (1-9): 8

Summary report exported successfully!

Press Enter to continue...
```

*The output above is an example; the actual report filename and results depend on the data and export time.*

## Project data and reports

The application uses JSON files such as `book_list.json` and `inventory.json` for saved data. Excel summary report is saved `book_report.xlsx` file.
