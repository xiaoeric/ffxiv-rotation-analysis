from config import CLIENT_ID, CLIENT_SECRET
from fflogsapi import FFLogsClient
from fflogsapi.reports import FFLogsFight
from typing import Any
import os, json, sys
from data import job_code_to_slug, job_slug_to_code

def construct_filter_string(filters: dict[str, Any]) -> str:
    prepped_filters = []
    for key, f in filters.items():
        filter = ''
        if type(f) is str:
            # escape quotes
            f = f.replace('"', '\\"')
            f = f.replace('\'', '\\"')
            if key == 'dataType':
                filter = f'{key}: {f}'
            else:
                filter = f'{key}: "{f}"'
        elif type(f) is bool:
            # bool type must be lowercase
            filter = f'{key}: {str(f).lower()}'
        else:
            filter = f'{key}: {f}'
        prepped_filters.append(filter)
    return ', '.join(prepped_filters)

def _prepare_data_filters(fight: FFLogsFight, filters: dict[str, Any]) -> tuple[str, dict[str, Any]]:
    '''
    Turn a dictionary of filters into a GraphQL filter string

    Returns:
        A filter string usable in GQL queries

    Raises:
        ValueError if the filter attempts to get events out of the fight's time bounds
    '''
    fight_start, fight_end = fight.start_time(), fight.end_time()

    # defaulting for start/end times.
    # also check that if custom start/end times were supplied, they are within the fight
    if 'startTime' not in filters:
        filters['startTime'] = fight_start
    elif filters['startTime'] < fight_start:
        raise ValueError('Cannot retrieve fight events before the fight has started!')
    if 'endTime' not in filters:
        filters['endTime'] = fight_end
    elif filters['endTime'] > fight_end:
        raise ValueError('Cannot retrieve fight events after the fight has ended!')

    return construct_filter_string(filters), filters

def filter_events(fight: FFLogsFight, filters: dict[str, Any] = {}) -> list[dict[str, Any]]:
    if fight.duration() == 0:
        return None

    filter_string, filters = _prepare_data_filters(fight, filters.copy())

    # used for pagination
    desired_end = filters['endTime']

    result = fight.report._query_data(f'events({filter_string}) {{ data, nextPageTimestamp }}')
    fight_events = result['events']['data']

    # Check if there are more pages to this fight.
    # If so, retrieve all of them and merge the data.
    next_page = result['events']['nextPageTimestamp']
    while next_page and next_page < desired_end:
        filters['startTime'] = next_page

        filter_string = construct_filter_string(filters)
        result = fight.report._query_data(
            f'events({filter_string}) {{ data, nextPageTimestamp }}'
        )
        events = result['events']['data']
        fight_events += events
        next_page = result['events']['nextPageTimestamp']

    return fight_events

reportIDs = []
fightIDs = []
jobSlug = jobCode = ""

if len(sys.argv) == 2:
    jobSlug = sys.argv[1]

    entries = []
    with open(f"{jobSlug}/report_ids.txt", "r") as f:
        entries = f.read().split("\n")
    
    zoneIDs = [int(entry.split("_")[0]) for entry in entries]
    reportIDs = [entry.split("_")[1] for entry in entries]
    fightIDs = [int(entry.split("_")[2]) for entry in entries]
elif len(sys.argv) == 4:
    reportIDs = [sys.argv[1]]
    fightIDs = [int(sys.argv[2])]
    jobSlug = sys.argv[3]
else:
    print("Incorrent number of arguments")
    exit()

if len(jobSlug) == 3:
    jobCode = jobSlug
    jobSlug = job_code_to_slug[jobSlug]
else:
    jobCode = job_slug_to_code[jobSlug]

client = FFLogsClient(CLIENT_ID, CLIENT_SECRET)

ability_names = {}
ability_names_fpath = "ability_names.json"
if os.path.isfile(ability_names_fpath):
    with open(ability_names_fpath, "r") as f:
        ability_names = json.load(f)

for i in range(len(reportIDs)):
    zoneID = zoneIDs[i]
    reportID = reportIDs[i]
    fightID = fightIDs[i]

    # skip anonymous reports
    if reportID.startswith("a:"):
        continue

    report = client.get_report(reportID)
    fight = report.fight(fightID)
    outfile_path = f"{jobCode}/{zoneID}_{reportID}_{fightID}.txt"

    # skip downloading logs that already exist
    if os.path.isfile(outfile_path):
        continue

    # check if any abilities unaccounted for, add if needed
    for ability in report.abilities():
        if ability.game_id not in ability_names:
            ability_names[ability.game_id] = ability.name

    # select player by job
    sourceID = -1
    
    
    try:
        player_details = fight.player_details()
    except Exception as e:
        print(f"Unable to get player details for {zoneID}_{reportID}_{fightID}: {e}")
        continue

    for player in player_details:
        # currently selects first char that has job
        if player.job.slug == jobSlug:
            sourceID = player.id
            break

    print(f"Downloading log {outfile_path}... ({i+1}/{len(reportIDs)})")
    casts = []
    for event in filter_events(fight, {"sourceID": sourceID, "dataType": "Casts"}):
        abilityID = str(event["abilityGameID"])
        if abilityID in ability_names:
            casts.append(ability_names[abilityID])
        else:
            casts.append(abilityID)

    
    with open(outfile_path, "w") as f:
        f.write("\n".join(casts))

with open(ability_names_fpath, "w") as f:
    json.dump(ability_names, f, indent=4)

client.close()
client.save_cache()