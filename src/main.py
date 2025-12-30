import argparse
import json
import logging
import os
from pathlib import Path

import pandas as pd
from tqdm import tqdm

from src.helpers import fetch
from src.parser import parse_anime_detail, parse_search_results
from src.config import BASE_URL

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

def search(query: str, page: int = 1) -> list[dict]:
    url = f"{BASE_URL}/search?q={query}&p={page}"
    resp = fetch(url)
    return parse_search_results(resp.text)

def get_anime(anime_id: int) -> dict:
    url = f"{BASE_URL}/a{anime_id}"
    resp = fetch(url)
    return parse_anime_detail(resp.text)

def main():
    parser = argparse.ArgumentParser(description="AnimeDB Scraper")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # Search command
    sp_search = sub.add_parser("search", help="Search anime by keyword")
    sp_search.add_argument("keyword", type=str, help="Search term")
    sp_search.add_argument("--pages", "-p", type=int, default=1,
                          help="Number of result pages to fetch")

    # Detail command
    sp_detail = sub.add_parser("detail", help="Get anime detail by ID")
    sp_detail.add_argument("id", type=int, help="AnimeDB numeric ID")

    args = parser.parse_args()

    if args.cmd == "search":
        all_results = []
        for page in range(1, args.pages + 1):
            logging.info(f"Fetching page {page}")
            results = search(args.keyword, page)
            all_results.extend(results)

        df = pd.DataFrame(all_results)
        out_file = Path("data") / f"{args.keyword.replace(' ', '_')}_search.csv"
        os.makedirs(out_file.parent, exist_ok=True)
        df.to_csv(out_file, index=False)
        print(f"Saved {len(df)} results to {out_file}")

    elif args.cmd == "detail":
        data = get_anime(args.id)
        out_file = Path("data") / f"{args.id}.json"
        os.makedirs(out_file.parent, exist_ok=True)
        with open(out_file, "w", encoding="utf-8") as fp:
            json.dump(data, fp, ensure_ascii=False, indent=2)
        print(f"Saved details to {out_file}")

if __name__ == "__main__":
    main()