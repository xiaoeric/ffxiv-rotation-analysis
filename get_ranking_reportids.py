from config import CLIENT_ID, CLIENT_SECRET
from fflogsapi import FFLogsClient
from data import job_code_to_slug, zones
import sys, os

def get_report_ids(client: FFLogsClient, zone: int, spec: str) -> list[str]:
    report_ids = []
    encounters = client.get_zone(zone).encounters()
    print(f"Getting top rankings reports for zone {zone}: {zones[zone]}...")
    for encounter in encounters:
        rankings = encounter.character_rankings({"specName": spec})["rankings"]
        top_ranking = rankings[0]
        code = top_ranking["report"]["code"]
        fightID = top_ranking["report"]["fightID"]
        report_ids.append(f"{zone}_{code}_{fightID}")
    return report_ids

client = FFLogsClient(CLIENT_ID, CLIENT_SECRET)
report_ids = []

if len(sys.argv) == 2:
    job_code = sys.argv[1]
    spec = job_code_to_slug[job_code]
    if not os.path.isdir(job_code):
        os.makedirs(job_code)
    for z in zones:
        report_ids += get_report_ids(client, z, spec)
elif len(sys.argv) == 3:
    zone = int(sys.argv[1])
    job_code = sys.argv[2]
    spec = job_code_to_slug[job_code]
    if not os.path.isdir(job_code):
        os.makedirs(job_code)
    report_ids = get_report_ids(client, zone, spec)
else:
    print("Incorrect number of arguments")
    client.close()
    exit()

with open(f"{job_code}/report_ids.txt", "w") as f:
    f.write("\n".join(report_ids))

print("Done")

client.close()