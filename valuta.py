import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--key")
args = parser.parse_args()

print(args.key)