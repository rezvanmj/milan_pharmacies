"""
Step 5: Download the official list of pharmacies of the Comune di Milano
through the CKAN Data API, and save it unchanged in data/raw/.

Dataset page: https://dati.comune.milano.it/dataset/ds501_farmacie-nel-comune-di-milano
"""

import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

# ---------------------------------------------------------------------------
# 1. Settings
# ---------------------------------------------------------------------------

# The CKAN API function that reads rows from a dataset
API_URL = "https://dati.comune.milano.it/api/3/action/datastore_search"

# Which file to read: the pharmacies file (from the dataset's resource page)
RESOURCE_ID = "0c9f45b3-373e-4528-ac40-c8e474aad605"
PAGE_SIZE = 1000
# Tell the server who is asking 
HEADERS = {"User-Agent": "milan-pharmacy-student-project (Universita di Milano-Bicocca)"}

# Where to save the result: <project folder>/data/raw/comune_pharmacies.json
PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_ROOT / "data" / "raw" / "comune_pharmacies.json"


# ---------------------------------------------------------------------------
# 2. Download all records, page by page
# ---------------------------------------------------------------------------

def download_all_records():
    all_records = []   # every row we collect goes in this list
    offset = 0         # how many rows to skip; starts at 0 (the first page)
    total = None       # total number of rows, told to us by the API
    fields = None      # column names and types, told to us by the API

    while True:
        params = {"resource_id": RESOURCE_ID, "limit": PAGE_SIZE, "offset": offset}
        response = requests.get(API_URL, params=params, headers=HEADERS, timeout=60)

        # Stop with a clear error if the server answered with an error (e.g. 404, 500)
        response.raise_for_status()

        body = response.json()
        if not body.get("success"):
            raise RuntimeError(f"The API returned an error: {body.get('error')}")

        result = body["result"]

        # On the first page, remember the total and the column list
        if total is None:
            total = result["total"]
            fields = result["fields"]
            print(f"The API says there are {total} records in total.")

        page = result["records"]
        all_records.extend(page)
        print(f"  downloaded {len(all_records)} of {total}")

        # Stop when we have everything, or when a page comes back empty
        if len(all_records) >= total or len(page) == 0:
            break

        # Otherwise move to the next page and wait a little, to be gentle with the server
        offset += PAGE_SIZE
        time.sleep(0.5)

    return all_records, fields, total


# ---------------------------------------------------------------------------
# 3. Save the raw data, exactly as received
# ---------------------------------------------------------------------------

def save_raw(records, fields):
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)   # create data/raw/ if missing
    content = {
        "source": API_URL,
        "resource_id": RESOURCE_ID,
        "downloaded_at_utc": datetime.now(timezone.utc).isoformat(),
        "fields": fields,
        "records": records,
    }
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(content, f, ensure_ascii=False, indent=2)
    print(f"Saved to {OUTPUT_FILE}")


# ---------------------------------------------------------------------------
# 4. Quick checks (first look at the data quality)
# ---------------------------------------------------------------------------

def is_filled(value):
    return value is not None and str(value).strip() not in ("", "-")


def quick_checks(records, total):
    print("\n--- Quick checks ---")
    print(f"Records saved: {len(records)} (API total: {total})")
    if len(records) != total:
        print("WARNING: the number of saved records is different from the API total!")

    with_coordinates = sum(1 for r in records if is_filled(r.get("LATITUDINE")) and is_filled(r.get("LONGITUDINE")))
    with_nil = sum(1 for r in records if is_filled(r.get("NIL")))
    with_vat = sum(1 for r in records if is_filled(r.get("PARTITA_IVA")))

    print(f"With coordinates:  {with_coordinates}")
    print(f"With NIL:          {with_nil}")
    print(f"With VAT number:   {with_vat}")

    if records:
        print("\nExample record:")
        print(json.dumps(records[0], ensure_ascii=False, indent=2))


# ---------------------------------------------------------------------------
# 5. Run everything
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    print("Downloading pharmacies from the Comune di Milano CKAN API...")
    records, fields, total = download_all_records()
    save_raw(records, fields)
    quick_checks(records, total)
