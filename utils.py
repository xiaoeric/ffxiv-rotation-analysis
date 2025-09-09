from data import *
from functools import reduce
import math
from collections import defaultdict
import numpy as np

class LogResults:
    def __init__(self, action_counts: dict[str, int], transition_counts: dict[tuple[str, str], int]):
        self.action_counts = action_counts
        self.transition_counts = transition_counts
        self.actions = list(self.action_counts.keys())

        self.adjacency_mat = defaultdict(lambda: defaultdict(int))
        self.inverse_adj_mat = defaultdict(lambda: defaultdict(int))
        for transition in self.transition_counts:
            count = self.transition_counts[transition]
            src, dest = transition
            if src == dest:  # ignore self transitions for now
                continue
            self.adjacency_mat[src][dest] += count
            self.inverse_adj_mat[dest][src] += count

    def from_single_log(log: list[str], job_id: str, exclude=[]):
        change = action_change[job_id]
        log = [try_action_change(act, change) for act in log]

        actions, transitions = process_log(log, job_id, exclude=exclude)

        action_counts = {act: 0 for act in actions}
        for action in log:
            action_counts[action] += 1
        
        return LogResults(action_counts, transitions)

    def from_list_logs(logs: list[list[str]], job_id: str, exclude=[]):
        change = action_change[job_id]
        logs = [[try_action_change(act, change) for act in log] for log in logs]

        action_counts_list = [count_actions(log, exclude=exclude) for log in logs]
        transition_counts_list = [count_transitions(log, exclude=exclude) for log in logs]

        action_counts = reduce(combine_dict_counts, action_counts_list, {})
        transitions = reduce(combine_dict_counts, transition_counts_list, {})

        return LogResults(action_counts, transitions)
        
    def get_actions(self):
        return self.actions

    def get_transitions(self):
        return self.transition_counts
    
    def get_action_counts(self):
        return self.action_counts
    
    def get_adjecency_mat(self):
        return self.adjacency_mat
    
    def get_inverse_adjacency_mat(self):
        return self.inverse_adj_mat
    
    # for given action, return top n preceding actions in log with counts
    def get_preceding(self, action: str) -> tuple[list[str], list[int]]:
        counts = []
        for transition in self.transition_counts:
            src, dest = transition
            if dest != action or src == dest:  # exclude self transitions
                continue
            count = self.transition_counts[transition]
            counts.append((src, count))

        counts = sorted(counts, key=lambda tup: tup[1], reverse=True)

        return [s for s, _ in counts], [c for _, c in counts]
    
    def get_following(self, action: str) -> tuple[list[str], list[int]]:
        counts = []
        for transition in self.transition_counts:
            src, dest = transition
            if src != action or src == dest:
                continue
            count = self.transition_counts[transition]
            counts.append((dest, count))

        counts = sorted(counts, key=lambda tup: tup[1], reverse=True)

        return [s for s, _ in counts], [c for _, c in counts]
    
    def get_connecting_counts(self, action: str) -> dict[str, int]:
        counts = {}
        for transition in self.transition_counts:
            src, dest = transition
            count = self.transition_counts[transition]
            if src == dest:
                continue
            elif src == action:
                if dest not in counts:
                    counts[dest] = count
                else:
                    counts[dest] += count
            elif dest == action:
                if src not in counts:
                    counts[src] = count
                else:
                    counts[src] += count

        return counts

def calc_strain(key: str, mod_strain=False) -> float:
    k = key[-1]
    key_phys = keys_to_phys_coords[k]
    if k in a_side:
        strafe_phys = keys_to_phys_coords["ring"]
    elif k in d_side:
        strafe_phys = keys_to_phys_coords["index"]
    else:
        print(f"Unknown key {key}")
        exit()
    lateral_strain = math.sqrt((key_phys[0] - strafe_phys[0]) ** 2 + (key_phys[1] - strafe_phys[1]) ** 2)
    if mod_strain:
        return math.sqrt(lateral_strain ** 2 + 1)
    else:
        return lateral_strain

def calc_euclidean_key_distance(key1: str, key2: str) -> float:
    mod1 = key_to_coords(key1)[1]
    mod2 = key_to_coords(key2)[1]
    mod_dist = abs(mod1 - mod2)
    key_phys1 = keys_to_phys_coords[key1[-1]]
    key_phys2 = keys_to_phys_coords[key2[-1]]
    key_dist = math.sqrt((key_phys1[0] - key_phys2[0]) ** 2 + (key_phys1[1] - key_phys2[1]) ** 2)
    return math.sqrt(mod_dist ** 2 + key_dist ** 2)

def calc_manhattan_key_distance(key1: str, key2: str) -> float:
    mod1 = key_to_coords(key1)[1]
    mod2 = key_to_coords(key2)[1]
    mod_dist = abs(mod1 - mod2)
    key_phys1 = keys_to_phys_coords[key1[-1]]
    key_phys2 = keys_to_phys_coords[key2[-1]]
    key_dist = math.sqrt((key_phys1[0] - key_phys2[0]) ** 2 + (key_phys1[1] - key_phys2[1]) ** 2)
    return mod_dist + key_dist

def calc_finger_distance(key1: str, key2: str) -> float:
    # same side of wasd, accessed by same finger
    if (key1[-1] in a_side and key2[-1] in a_side) or (key1[-1] in d_side and key2[-1] in d_side):
        if key1 == key2:
            return calc_strain(key2)
        else:
            return calc_euclidean_key_distance(key1, key2)
    else:
        mod1 = key_to_coords(key1)[1]
        mod2 = key_to_coords(key2)[1]
        mod_dist = abs(mod1 - mod2)
        if mod_dist == 1:
            if mod1 == 0:
                return calc_strain(key1) + calc_strain(key2, True)
            elif mod2 == 0:
                return calc_strain(key1, True) + calc_strain(key2)
            else:
                print("Unexpected control flow")
                exit()
        elif mod_dist == 2:
            return calc_strain(key1, True) + calc_strain(key2, True)
        else:
            return calc_strain(key1) + calc_strain(key2)

def key_to_coords(key: str) -> tuple[int, int]:
    if len(key) == 2:
        mod = key[0]
        key = key[1]
        if mod == "s":
            return keys[key], 1
        elif mod == "a":
            return keys[key], -1  # try modelling difficulty of hitting alt vs shift
        else:
            print(f"Unknown key {key}")
            exit()
    elif len(key) == 1:
        return keys[key], 0
    else:
        print(f"Unknown key {key}")
        exit()

def try_action_change(action: str, change: dict[str, str]) -> str:
    return change[action] if action in change else action

def exclude_from_log(log: list[str], exclude: list[str]) -> list[str]:
    if len(exclude) > 0:
        log = [x for x in log if x not in exclude]
    return log

def combine_dict_counts(d1: dict[str, int], d2: dict[str, int]) -> dict[str, int]:
    d3 = d1.copy()
    for k in d2:
        count = d2[k]
        if k not in d1:
            d3[k] = count
        else:
            d3[k] += count
    return d3

def normalize_counts(counts: list[int]) -> list[float]:
    total_count = sum(counts)
    counts = [c/total_count for c in counts]
    return counts

def inverse_preceding_action_frequency(action: str, results: LogResults):
    """
    IPAF = log (total number of actions / number of unique actions preceding action)
    """
    num_actions = len(results.get_actions())
    transitions = results.get_transitions()

    num_preceding = sum([1 for _, d in transitions.keys() if d == action])
    return math.log(num_actions/num_preceding)

def inverse_following_action_frequency(action: str, results: LogResults):
    num_actions = len(results.get_actions())
    transitions = results.get_transitions()

    num_preceding = sum([1 for s, _ in transitions.keys() if s == action])
    return math.log(num_actions/num_preceding)

def read_file(filename: str) -> list[str]:
    log = []
    with open(filename, "r") as f:
        log = f.read().split("\n")
    return log

def process_log(log: list[str], job_id: str, exclude=[]) -> tuple[list[str], dict[tuple[str, str], int]]:
    states = []
    transition_counts = {}
    change = action_change[job_id]

    log = exclude_from_log(log, exclude)

    for i in range(len(log)-1):
        curr = try_action_change(log[i], change)
        if curr not in states:
            states.append(curr)

        next = try_action_change(log[i+1], change)
        trans = (curr, next)
        if trans not in transition_counts:
            transition_counts[trans] = 1
        else:
            transition_counts[trans] += 1

    last = try_action_change(log[-1], change)
    if last not in states:
        states.append(last)

    return states, transition_counts

def count_actions(log: list[str], exclude=[]) -> dict[str, int]:
    action_counts = {}

    log = exclude_from_log(log, exclude)

    for action in log:
        if action not in action_counts:
            action_counts[action] = 1
        else:
            action_counts[action] += 1
    
    return action_counts

def count_transitions(log: list[str], exclude=[]) -> dict[tuple[str, str], int]:
    transition_counts = {}

    log = exclude_from_log(log, exclude)

    for i in range(len(log)-1):
        curr = log[i]
        next = log[i+1]
        trans = (curr, next)
        if trans not in transition_counts:
            transition_counts[trans] = 1
        else:
            transition_counts[trans] += 1
    
    return transition_counts

def create_distance_mat():
    dist_mat = [[calc_finger_distance(i,j) for j in hotbar_keys] for i in hotbar_keys]
    return np.array(dist_mat)

def create_flow_mat(results: LogResults, job_code: str):
    ordered_actions = job_actions[job_code]

    len_diff = len(hotbar_keys) - len(ordered_actions)
    if len_diff > 0:
        ordered_actions += ["dummy"] * len_diff

    adj_mat = results.get_adjecency_mat()
    flow_mat = [[adj_mat[i][j] for j in ordered_actions] for i in ordered_actions]
    return np.array(flow_mat)