"""Count failed authentication events in a local CSV."""
import argparse
import csv
from collections import Counter

def summarize(rows, threshold=3):
    if threshold < 1:
        raise ValueError("threshold must be positive")
    counts = Counter((row["src_ip"], row["user"]) for row in rows
                     if row["action"].strip().lower() == "failed")
    return [(ip, user, count) for (ip, user), count in sorted(counts.items())
            if count >= threshold]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path")
    parser.add_argument("--threshold", type=int, default=3)
    args = parser.parse_args()
    if args.threshold < 1:
        parser.error("threshold must be positive")
    with open(args.csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if not {"src_ip", "user", "action"}.issubset(reader.fieldnames or []):
            parser.error("CSV must contain src_ip, user, action")
        for ip, user, count in summarize(reader, args.threshold):
            print(f"Review: {ip} {user} failures={count}")

if __name__ == "__main__":
    main()
