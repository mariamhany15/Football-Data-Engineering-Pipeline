import json
from pathlib import Path
import psycopg2
import os
from dotenv import load_dotenv

file_path = Path(__file__).parent / "data" / "matches.json"

with open(file_path, "r") as file:
    data = json.load(file)

matches = data["matches"]
teams = {}

for match in matches:
    home_team = match["homeTeam"]
    away_team = match["awayTeam"]

    teams[home_team["id"]] = home_team
    teams[away_team["id"]] = away_team


for team in teams.values():
    print(team)
team_records = []

for team in teams.values():
    team_record = (
        team["id"],
        team["name"],
        team["shortName"],
        team["tla"],
        team["crest"]
    )

    team_records.append(team_record)

print("Prepared team records:", len(team_records))
print(team_records[0])

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

connection = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)
cursor = connection.cursor()

insert_teams_query = """
INSERT INTO silver.teams (
    team_id,
    name,
    short_name,
    tla,
    crest
)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (team_id)
DO UPDATE SET
    name = EXCLUDED.name,
    short_name = EXCLUDED.short_name,
    tla = EXCLUDED.tla,
    crest = EXCLUDED.crest;
"""

cursor.executemany(insert_teams_query, team_records)

connection.commit()
competitions = {}

for match in matches:
    competition = match["competition"]

    competitions[competition["id"]] = competition

competition_records = []

for competition in competitions.values():
    competition_record = (
        competition["id"],
        competition["name"],
        competition["code"],
        competition["type"],
        competition["emblem"]
    )

    competition_records.append(competition_record)
insert_competitions_query = """
INSERT INTO silver.competitions (
    competition_id,
    name,
    code,
    type,
    emblem
)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (competition_id)
DO UPDATE SET
    name = EXCLUDED.name,
    code = EXCLUDED.code,
    type = EXCLUDED.type,
    emblem = EXCLUDED.emblem;
"""

cursor.executemany(insert_competitions_query, competition_records)

connection.commit()

print("Competitions loaded successfully!")
print(competition_records)
print("Unique competitions:", len(competitions))

print("Teams loaded successfully!")
print("Database connection successful!")
seasons = {}

for match in matches:
    season = match["season"]
    seasons[season["id"]] = season

print("Unique seasons:", len(seasons))
print(list(seasons.values())[0])
season_records = []

for season in seasons.values():
    season_record = (
        season["id"],
        season["startDate"],
        season["endDate"],
        season["currentMatchday"],
        season["winner"]
    )

    season_records.append(season_record)

print(season_records)
insert_seasons_query = """
INSERT INTO silver.seasons (
    season_id,
    start_date,
    end_date,
    current_matchday,
    winner
)
VALUES (%s, %s, %s, %s, %s)
ON CONFLICT (season_id)
DO UPDATE SET
    start_date = EXCLUDED.start_date,
    end_date = EXCLUDED.end_date,
    current_matchday = EXCLUDED.current_matchday,
    winner = EXCLUDED.winner;
"""

cursor.executemany(insert_seasons_query, season_records)
connection.commit()

print("Seasons loaded successfully!")
areas = {}

for match in matches:
    area = match["area"]
    areas[area["id"]] = area

print("Unique areas:", len(areas))
print(list(areas.values())[0])
area_records = []

for area in areas.values():
    area_record = (
        area["id"],
        area["name"],
        area["code"],
        area["flag"]
    )

    area_records.append(area_record)

print(area_records)
insert_areas_query = """
INSERT INTO silver.areas (
    area_id,
    name,
    code,
    flag
)
VALUES (%s, %s, %s, %s)
ON CONFLICT (area_id)
DO UPDATE SET
    name = EXCLUDED.name,
    code = EXCLUDED.code,
    flag = EXCLUDED.flag;
"""

cursor.executemany(insert_areas_query, area_records)
connection.commit()

print("Areas loaded successfully!")
referees = {}

for match in matches:
    for referee in match["referees"]:
        referees[referee["id"]] = referee

print("Unique referees:", len(referees))
print(list(referees.values())[:5])
referee_records = []

for referee in referees.values():

    referee_record = (
        referee["id"],
        referee["name"],
        referee["type"],
        referee["nationality"]
    )

    referee_records.append(referee_record)

print("Prepared referee records:", len(referee_records))
print(referee_records[:5])
insert_referees_query = """
INSERT INTO silver.referees (
    referee_id,
    name,
    type,
    nationality
)
VALUES (%s, %s, %s, %s)
ON CONFLICT (referee_id)
DO UPDATE SET
    name = EXCLUDED.name,
    type = EXCLUDED.type,
    nationality = EXCLUDED.nationality;
"""

cursor.executemany(insert_referees_query, referee_records)
connection.commit()

print("Referees loaded successfully!")
print(matches[0])
match_records = []

for match in matches:

    score = match["score"]

    full_time = score["fullTime"] or {}
    half_time = score["halfTime"] or {}

    match_record = (
        match["id"],
        match["utcDate"],
        match["status"],
        match["matchday"],
        match["stage"],
        match["lastUpdated"],

        match["homeTeam"]["id"],
        match["awayTeam"]["id"],

        match["competition"]["id"],
        match["season"]["id"],
        match["area"]["id"],

        score["winner"],
        score["duration"],

        full_time.get("home"),
        full_time.get("away"),

        half_time.get("home"),
        half_time.get("away")
    )

    match_records.append(match_record)

print("Prepared matches:", len(match_records))
print(match_records[0])
print("Total records:", len(match_records))

print("First match record:")
print(match_records[0])

print("Missing full-time home scores:",
      sum(1 for record in match_records if record[13] is None))

print("Missing full-time away scores:",
      sum(1 for record in match_records if record[14] is None))

print("Missing half-time home scores:",
      sum(1 for record in match_records if record[15] is None))

print("Missing half-time away scores:",
      sum(1 for record in match_records if record[16] is None))
insert_matches_query = """
INSERT INTO silver.matches (
    match_id,
    utc_date,
    status,
    matchday,
    stage,
    last_updated,
    home_team_id,
    away_team_id,
    competition_id,
    season_id,
    area_id,
    winner,
    duration,
    home_score_full_time,
    away_score_full_time,
    home_score_half_time,
    away_score_half_time
)
VALUES (
    %s, %s, %s, %s, %s, %s, %s, %s, %s,
    %s, %s, %s, %s, %s, %s, %s, %s
)
ON CONFLICT (match_id)
DO UPDATE SET
    utc_date = EXCLUDED.utc_date,
    status = EXCLUDED.status,
    matchday = EXCLUDED.matchday,
    stage = EXCLUDED.stage,
    last_updated = EXCLUDED.last_updated,
    home_team_id = EXCLUDED.home_team_id,
    away_team_id = EXCLUDED.away_team_id,
    competition_id = EXCLUDED.competition_id,
    season_id = EXCLUDED.season_id,
    area_id = EXCLUDED.area_id,
    winner = EXCLUDED.winner,
    duration = EXCLUDED.duration,
    home_score_full_time = EXCLUDED.home_score_full_time,
    away_score_full_time = EXCLUDED.away_score_full_time,
    home_score_half_time = EXCLUDED.home_score_half_time,
    away_score_half_time = EXCLUDED.away_score_half_time;
"""

cursor.executemany(insert_matches_query, match_records)
connection.commit()

print("Matches loaded successfully!")
match_referee_records = []

for match in matches:

    for referee in match["referees"]:

        match_referee_record = (
            match["id"],
            referee["id"]
        )

        match_referee_records.append(match_referee_record)

print("Match-referee records:", len(match_referee_records))
print(match_referee_records[:10])
insert_match_referees_query = """
INSERT INTO silver.match_referees (
    match_id,
    referee_id
)
VALUES (%s, %s)
ON CONFLICT (match_id, referee_id)
DO NOTHING;
"""

cursor.executemany(
    insert_match_referees_query,
    match_referee_records
)

connection.commit()

print("Match-referee relationships loaded successfully!")
cursor.close()
connection.close()