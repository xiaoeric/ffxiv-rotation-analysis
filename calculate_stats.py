import sys, re, os
from utils import *
from scipy.stats import entropy
import pandas as pd

if len(sys.argv) == 2:
    # accepts job code as argument
    job_code = sys.argv[1].lower()

    # read logs in job folder
    logs = []
    regex = re.compile("[0-9]+_[A-Za-z0-9]{16}_[0-9]+.txt")
    for filename in os.listdir(job_code):
        if regex.match(filename):
            log = read_file(f"{job_code}/{filename}")
            logs.append(log)
    assert len(logs) > 0

    # obtain basic results from logs
    results: LogResults = LogResults.from_list_logs(
        logs, 
        job_code, 
        exclude=["Medicated", "Sprint"] + limit_breaks + dashes + toggles
    )
    assert len(results.get_actions()) > 0

    entropies = []
    for a in results.get_actions():
        connecting = results.get_connecting_counts(a)
        e = entropy(list(connecting.values()))
        entropies.append((a, round(e, 3)))
    action_counts = results.get_action_counts()
    scores = [(a, e * action_counts[a], e) for a, e in entropies]
    # scores = sorted(scores, key=lambda tup: tup[1], reverse=True)
    # for i, tup in enumerate(scores):
    #     a, score, e = tup
    #     print(f"{a}: {round(score, 3)} (count: {action_counts[a]}, entropy: {round(e, 3)})")

    # construct DataFrame
    actions = results.get_actions()
    actions_df = pd.DataFrame(
        data={
            "count":    [results.get_action_counts()[a] for a in actions],
            "entropy":  [e for _, e in entropies],
            "score":    [s for _, s, _ in scores],
        },
        index=actions
    )

    # calculate prob of preceding and following actions across neighbors for all actions
    N = len(actions)
    b_probs = defaultdict(lambda: defaultdict(float))
    z_probs = defaultdict(lambda: defaultdict(float))
    b_tfidfs = defaultdict(lambda: defaultdict(float))
    z_tfidfs = defaultdict(lambda: defaultdict(float))
    z_aug_tfidfs = defaultdict(lambda: defaultdict(float))
    b_aug_tfidfs = defaultdict(lambda: defaultdict(float))
    for a in actions:
        z_actions, z_counts = results.get_preceding(a)
        b_actions, b_counts = results.get_following(a)

        z_norm = normalize_counts(z_counts)
        b_norm = normalize_counts(b_counts)
        z_max_prob = max(z_norm)
        b_max_prob = max(b_norm)

        z_idf = math.log(N / len(z_actions))
        b_idf = math.log(N / len(b_actions))

        for i in range(len(z_actions)):
            z = z_actions[i]
            z_prob = z_norm[i]
            z_probs[z][a] = z_prob
            z_tfidfs[z][a] = z_prob * z_idf
            z_aug_tf = 0.5 + (0.5 * z_prob / z_max_prob)
            z_aug_tfidfs[z][a] = z_aug_tf * z_idf
        
        for i in range(len(b_actions)):
            b = b_actions[i]
            b_prob = b_norm[i]
            b_probs[a][b] = b_prob
            b_tfidfs[a][b] = b_prob * b_idf
            b_aug_tf = 0.5 + (0.5 * b_prob / b_max_prob)
            b_aug_tfidfs[a][b] = b_aug_tf * b_idf

    transitions = results.get_transitions().keys()
    transition_counts = results.get_transitions()
    transitions_df = pd.DataFrame(
        data={
            "src":      [s for s, _ in transitions],
            "dst":      [d for _, d in transitions],
            "count":    [results.get_transitions()[(s, d)] for s, d in transitions],
            "b_prob":   [b_probs[s][d] for s, d in transitions],
            "z_prob":   [z_probs[s][d] for s, d in transitions],
            "b_tfidf":  [b_tfidfs[s][d] for s, d in transitions],
            "z_tfidf":  [z_tfidfs[s][d] for s, d in transitions],
            "b_aug_tfidf": [b_aug_tfidfs[s][d] for s, d in transitions],
            "z_aug_tfidf": [z_aug_tfidfs[s][d] for s, d in transitions]
        }
    )

    # calc keybind cost
    if job_code in keybinds:
        keybind_dists = []
        keybind_costs = []
        src_keybinds = []
        dst_keybinds = []
        finger_dists = []
        finger_costs = []
        job_keybinds = keybinds[job_code]
        for src, dst in transitions:
            if (src not in job_keybinds) or (dst not in job_keybinds) or (job_keybinds[src] == "") or (job_keybinds[dst] == ""):
                keybind_dists.append(0)
                keybind_costs.append(0)
                src_keybinds.append("")
                dst_keybinds.append("")
                finger_dists.append(0)
                finger_costs.append(0)
                continue

            count = transition_counts[(src, dst)]
            src_key = job_keybinds[src]
            dst_key = job_keybinds[dst]
            src_keybinds.append(src_key)
            dst_keybinds.append(dst_key)
            dist = calc_euclidean_key_distance(src_key, dst_key)
            keybind_dists.append(dist)
            keybind_costs.append(dist * count)
            finger_dist = calc_finger_distance(src_key, dst_key)
            finger_dists.append(finger_dist)
            finger_costs.append(finger_dist * count)

        transitions_df["src_keybind"] = src_keybinds
        transitions_df["dst_keybind"] = dst_keybinds
        transitions_df["keybind_dist"] = keybind_dists
        transitions_df["keybind_cost"] = keybind_costs
        transitions_df["finger_dist"] = finger_dists
        transitions_df["finger_cost"] = finger_costs

    # export dfs
    actions_df.to_csv(f"{job_code}/{job_code}_actions_df.csv")
    transitions_df.to_csv(f"{job_code}/{job_code}_transitions_df.csv")
else:
    print("Incorrect number of arguments")
    exit()