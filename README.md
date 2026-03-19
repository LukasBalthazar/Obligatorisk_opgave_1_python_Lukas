# Valuta CLI Converter

A simple command-line tool written in Python for converting currencies using the ExchangeRate API.

---

## Features

- Convert between currencies (e.g. USD → DKK)
- Store API key securely in a `.env` file
- Command-line interface using `argparse`
- Error handling for:
  - Missing API key
  - Network issues
  - Invalid API responses

---

## Requirements

- Python 3.10+
- Internet connection

Install dependencies:

```bash
pip install requests python-dotenv