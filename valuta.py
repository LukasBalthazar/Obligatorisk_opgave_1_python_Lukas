import argparse
from pathlib import Path

from dotenv import load_dotenv
import os

ENV_FILE = Path(".env")

def save_api_key(api_key: str) -> None: 
    ENV_FILE.write_text(f"API_KEY={api_key}\n", encoding="utf-8")

parser = argparse.ArgumentParser()
parser.add_argument("--key")
args = parser.parse_args()

if args.key:
    save_api_key(args.key)

print(args.key)