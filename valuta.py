import argparse
from pathlib import Path

import requests
from dotenv import load_dotenv
import os

ENV_FILE = Path(".env")

def save_api_key(api_key: str) -> None: 
    ENV_FILE.write_text(f"API_KEY={api_key}\n", encoding="utf-8")

def get_api_key(cli_key: str |None) -> str | None:
    if cli_key:
        save_api_key(cli_key)
        return cli_key
    
    load_dotenv(ENV_FILE)
    return os.getenv("API_KEY")

def convert_currency(api_key: str, from_currency: str, to_currency: str, amount: float) -> dict:
    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_currency}/{to_currency}/{amount}"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


parser = argparse.ArgumentParser(description="CLI tool for currency conversion")
parser.add_argument("--key", help="API key required for ExchangeRate-API")
args = parser.parse_args()

api_key = get_api_key(args.key)

if not api_key:
    print("No API key found.")
    print("Run the program like this the first time:")
    print("python valuta.py --key YOUR_API_KEY")
    raise SystemExit(1)

from_currency = input("From currency (for example USD): ").strip().upper()
to_currency = input("To currency (for example DKK): ").strip().upper()

try:
    amount = float(input("Amount: ").strip())
except ValueError:
    print("Amount must be a number.")
    raise SystemExit(1)

try:
    data = convert_currency(api_key, from_currency, to_currency, amount)
except requests.RequestException:
    print("Could not connect to the API.")
    raise SystemExit(1)

if data.get("result") != "success":
    error_type = data.get("error-type", "unknown error")
    print(f"API error: {error_type}")
    raise SystemExit(1)

conversion_result = data["conversion_result"]
conversion_rate = data["conversion_rate"]

print()
print(f"{amount} {from_currency} = {conversion_result} {to_currency}")
print(f"Rate: 1 {from_currency} = {conversion_rate} {to_currency}")