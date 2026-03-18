import argparse
from pathlib import Path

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

parser = argparse.ArgumentParser()
parser.add_argument("--key")
args = parser.parse_args()

api_key = get_api_key(args.key)

from_currency = input("From currency (for example USD): ").strip().upper()
to_currency = input("To currency (for example DKK): ").strip().upper()
amount = float(input("Amount: ").strip())