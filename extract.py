

import requests
from dotenv import load_dotenv
from pathlib import Path
import os
import json


# ==========================================
# 1. Load Environment Variables
# ==========================================

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

token = os.getenv("FOOTBALL_DATA_TOKEN")

if not token:
    raise ValueError("FOOTBALL_DATA_TOKEN is missing from .env")

print("Token loaded:", bool(token))


# ==========================================
# 2. API URL and Authentication
# ==========================================

url = "https://api.football-data.org/v4/competitions/PL/matches"

headers = {
    "X-Auth-Token": token
}


# ==========================================
# 3. Send API Request
# ==========================================

response = requests.get(url, headers=headers, timeout=30)

print("\nStatus Code:", response.status_code)

print(
    "Authenticated Client:",
    response.headers.get("X-Authenticated-Client")
)


# ==========================================
# 4. Check API Response
# ==========================================

if response.status_code == 200:

    data = response.json()

    # ======================================
    # 5. Save Raw API Response (Bronze Layer)
    # ======================================

    data_dir = Path(__file__).parent / "data"
    data_dir.mkdir(exist_ok=True)

    file_path = data_dir / "matches.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    print("\nData saved successfully!")

    # ======================================
    # 6. Extract Matches
    # ======================================

    matches = data.get("matches", [])

    print("Total matches:", len(matches))

    if matches:

        # ======================================
        # 7. Display First Match Information
        # ======================================

        first_match = matches[0]

        print("\nFirst Match Information:")

        print("Competition:", first_match["competition"]["name"])
        print("Match ID:", first_match["id"])
        print("Date:", first_match["utcDate"])
        print("Home Team:", first_match["homeTeam"]["name"])
        print("Away Team:", first_match["awayTeam"]["name"])
        print("Status:", first_match["status"])

        # ==================================
        # 8. Data Inspection (Schema Exploration)
        # ==================================

        print("\nMatch fields:")
        print(first_match.keys())

        print("\nHome Team fields:")
        print(first_match["homeTeam"].keys())

        print("\nAway Team fields:")
        print(first_match["awayTeam"].keys())

        print("\nCompetition fields:")
        print(first_match["competition"].keys())

        print("\nScore fields:")
        print(first_match["score"].keys())

        print("\nScore data:")
        print(first_match["score"])

        # ======================================
        # 9. Inspect Missing Values
        # ======================================

        fields_to_check = [
            "area",
            "season",
            "matchday",
            "stage",
            "group",
            "lastUpdated",
            "odds",
            "referees"
        ]

        print("\nMissing Values Report:")

        for field in fields_to_check:

            missing_count = sum(
                1
                for match in matches
                if match.get(field) is None
            )

            print(f"{field}: {missing_count} missing values")

        # ======================================
        # 10. Additional Data Inspection
        # ======================================

        print("\nAdditional Data Inspection:")

        print("Area sample:")
        print(first_match["area"])

        print("\nSeason sample:")
        print(first_match["season"])

        print("\nOdds sample:")
        print(first_match["odds"])

        print("\nReferees sample:")
        print(first_match["referees"])

        print(
            "\nEmpty referees lists:",
            sum(1 for match in matches if not match.get("referees"))
        )

        # ======================================
        # 11. Score Missing Values
        # ======================================

        print("\nScore missing values:")

        print(
            "Full-time score missing:",
            sum(
                1 for match in matches
                if match["score"]["fullTime"]["home"] is None
                or match["score"]["fullTime"]["away"] is None
            )
        )

        # ======================================
        # 12. Match Status Distribution
        # ======================================

        print("\nMatch Status Distribution:")

        status_counts = {}

        for match in matches:

            status = match["status"]

            if status not in status_counts:
                status_counts[status] = 0

            status_counts[status] += 1

        for status, count in status_counts.items():
            print(status, ":", count)

    else:
        print("\nNo matches found in API response.")

else:

    print("\nAPI Request Failed!")
    print("Status Code:", response.status_code)
    print("Response:", response.text)
