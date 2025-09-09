import sys, re, os
from utils import *

if len(sys.argv) == 2:
    job_code = sys.argv[1]
    logs = []
    regex = re.compile("[0-9]+_[A-Za-z0-9]{16}_[0-9]+.txt")

    for filename in os.listdir(job_code):
        if regex.match(filename):
            log = read_file(f"{job_code}/{filename}")
            logs.append(log)

    assert len(logs) > 0

    results: LogResults = LogResults.from_list_logs(
        logs, 
        job_code, 
        exclude=excluded_actions
    )
elif len(sys.argv) == 3:
    job_code = sys.argv[1]
    log_filepath = sys.argv[2]

    if log_filepath == "opener":
        log_filepath = f"{job_code}/{job_code}_opener_100.txt"
    
    log = read_file(log_filepath)
    results: LogResults = LogResults.from_list_logs(
        [log], 
        job_code, 
        exclude=excluded_actions
    )
else:
    print("Incorrect number of arguments")
    exit()

job_keybinds = calcd_keybinds #keybinds[job_code]
for a in results.get_actions():
    if a not in job_keybinds:
        print(f"Action \"{a}\" not assigned keybind")
        exit()

total_keybind_distance = 0
transitions = results.get_transitions()
for src, dst in transitions:
    count = transitions[(src, dst)]
    src_key = job_keybinds[src]
    dst_key = job_keybinds[dst]
    dist = calc_euclidean_key_distance(src_key, dst_key)
    total_keybind_distance += dist * count
    print(f"{src} to {dst}: {count} count, {round(dist, 2)} distance, {round(dist * count, 2)} total")

avg_keybind_distance = total_keybind_distance / (sum(results.get_action_counts().values()) - 1)

print(f"Log total keybind distance: {round(total_keybind_distance, 2)}")
print(f"Average keybind distance: {round(avg_keybind_distance, 2)}")