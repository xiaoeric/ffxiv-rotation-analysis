from pyvis.network import Network
from utils import *
from data import action_change
import sys, os, math, re
from scipy.stats import entropy
import igraph as ig
import plotly.io as pio
import plotly.graph_objs as go
import pandas as pd

def key_to_z(key: str) -> int:
    if key[0] == 's':
        return 1
    elif key[0] == 'a':
        return -1
    else:
        return 0

def convert_transitions_to_edges(transition_counts: dict[tuple[str, str], int], results: LogResults) -> list[tuple[str, str, int]]:
    edges = []
    max_count = max(transition_counts.values())
    for transition in transition_counts:
        src, dest = transition
        # handle auto transitions by ignoring them for now
        if src == dest:
            continue
        # simple count weighted edges
        # count = transition_counts[transition]
        # edges.append((src, dest, count / 4))

        # # probability threshold
        adj_mat = results.get_adjecency_mat()
        inv_mat = results.get_inverse_adjacency_mat()
        count = adj_mat[src][dest]
        # prob that src arrives at dest
        arrive_prob = count / sum(adj_mat[src].values())
        # prob that dest departed from src
        depart_prob = count / sum(inv_mat[dest].values())

        threshold = 0.17
        if arrive_prob >= threshold:
            edges.append((src, dest, arrive_prob))
        if depart_prob >= threshold:
            edges.append((src, dest, depart_prob))
    # for action in results.get_actions():
    #     nhbrs = results.get_adjecency_mat()[action]
    #     nhbr_actions = list(nhbrs.keys())
    #     nhbr_actions.index(action)
    #     nhbr_counts = [nhbrs[a] for a in nhbr_actions]
    #     total_count = sum(nhbr_counts)
    #     nhbr_probs = [c / total_count for c in nhbr_counts]

    #     for i in range(len(nhbr_actions)):
    #         a = nhbr_actions[i]
    #         p = nhbr_probs[i]
    #         if p >= 0.2:
    #             edges.append((action, a, p))

    return edges

def rank_by_tfidf(actions, tfs, idf_func, results):
    action_tfidfs = []
    for i in range(len(actions)):
        a = actions[i]
        idf = idf_func(a, results)
        tfidf = tfs[i] * idf
        action_tfidfs.append((a, tfidf))
    
    action_tfidfs = sorted(action_tfidfs, key=lambda tup: tup[1], reverse=True)

    return [a for a, _ in action_tfidfs], [round(t, 2) for _, t in action_tfidfs]

def create_title(action: str, results: LogResults) -> str:
    pre_actions, pre_counts = results.get_preceding(action)
    fol_actions, fol_counts = results.get_following(action)

    pre_norm = normalize_counts(pre_counts)
    fol_norm = normalize_counts(fol_counts)

    n = 3

    pre_norm = [round(x, 2) for x in pre_norm]
    before = "\n".join([f"- {pre_actions[i]}: {pre_norm[i]} ({pre_counts[i]})" for i in range(min(n, len(pre_counts)))])
    fol_norm = [round(x, 2) for x in fol_norm]
    after = "\n".join([f"- {fol_actions[i]}: {fol_norm[i]} ({fol_counts[i]})" for i in range(min(n, len(fol_counts)))])

    # pre_actions, pre_tfidfs = rank_by_tfidf(pre_actions, pre_norm, inverse_preceding_action_frequency, results)
    # pre_actions, fol_tfidfs = rank_by_tfidf(fol_actions, fol_norm, inverse_following_action_frequency, results)

    # before = "\n".join([f"- {pre_actions[i]}: {pre_tfidfs[i]}" for i in range(min(n, len(pre_actions)))])
    # after = "\n".join([f"- {fol_actions[i]}: {fol_tfidfs[i]}" for i in range(min(n, len(fol_actions)))])

    before_entropy = round(entropy(pre_norm), 2)
    after_entropy = round(entropy(fol_norm), 2)

    return f"""before ({before_entropy})
    {before}
    after ({after_entropy})
    {after}"""

def visualize_network_from_file(infile: str, outfile: str, job_id: str):
    log = read_file(infile)
    results = LogResults.from_single_log(log, job_id)
    # states = results.get_actions()
    transitions = results.get_transitions()
    action_counts = results.get_action_counts()

    net = Network()
    net.add_nodes(list(action_counts.keys()),
                  value=[math.log2(v) for v in action_counts.values()])
    edges = convert_transitions_to_edges(transitions, results)
    net.add_edges(edges)
    net.toggle_physics(True)
    net.show_buttons(filter_=['physics'])
    net.show(outfile, notebook=False)

def visualize_network_from_results(results: LogResults, outfile: str, job_code: str):
    transitions = results.get_transitions()
    action_counts = results.get_action_counts()
    actions = results.get_actions()

    # x = None
    # y = None
    # keybind = keybinds[job_code]
    # x = [key_to_coords(keybind[a])[0] * 100 for a in actions]
    # y = [key_to_coords(keybind[a])[1] * 100 for a in actions]
    # x = [keys_to_phys_coords[keybind[a][-1]][0] * 100 for a in actions]
    # y = [keys_to_phys_coords[keybind[a][-1]][1] * 100 for a in actions]
    # y = [y[i] + 25 if keybind[actions[i]][0] == 'a' else y[i] for i in range(len(actions))]
    # y = [y[i] - 25 if keybind[actions[i]][0] == 's' else y[i] for i in range(len(actions))]

    # todo: move this to somewhere else later
    opener_filepath = f"{job_code}/{job_code}_opener_100.txt"
    if os.path.isfile(opener_filepath):
        opener_log = read_file(opener_filepath)
    opener_results: LogResults = LogResults.from_list_logs([opener_log], job_code, exclude=["Medicated", "Sprint"] + limit_breaks + dashes)
    opener_edges = convert_transitions_to_edges(opener_results.get_transitions(), opener_results)

    net = Network()
    net.add_nodes(
        actions, 
        value=[v for v in action_counts.values()], 
        title=[create_title(a, results) for a in results.get_actions()],
        # x=x,
        # y=y,
    )
    for node in net.get_nodes():
        node = net.get_node(node)
        if node["label"] in opener_results.get_actions():
            node["color"] = "pink"

    edges = convert_transitions_to_edges(transitions, results)
    net.add_edges(edges)
    net.add_edges(opener_edges)
    opener_edges = {(s,d): w for s,d,w in opener_edges}
    for edge in net.get_edges():
        transition = (edge["from"], edge["to"])
        if transition in opener_edges:
            edge["color"] = "red"
            edge["weight"] = 1

    net.toggle_physics(True)
    net.show_buttons(filter_=["physics"])
    net.show(outfile, notebook=False)

def visualize_network_from_dfs(actions_df: pd.DataFrame, transitions_df: pd.DataFrame, outfile: str, job_code: str):
    pass
    
    # net = Network()
    # net.add_nodes(
    #     actions, 
    #     value=[v for v in action_counts.values()], 
    #     title=[create_title(a, results) for a in results.get_actions()],
    #     # x=x,
    #     # y=y,
    # )
    # edges = convert_transitions_to_edges(transitions, results)
    # net.add_edges(edges)
    # net.toggle_physics(True)
    # net.show_buttons(filter_=["physics"])
    # net.show(outfile, notebook=False)

def visualize_3d_network_from_results(results: LogResults, job_code: str):
    transition_counts = results.get_transitions()
    action_counts = results.get_action_counts()
    actions = results.get_actions()
    transitions = list(transition_counts.keys())

    a_idxr = {actions[i]: i for i in range(len(actions))}
    # t_idxr = {transitions[i]: i for i in range(len(transitions))}

    edges = [(a_idxr[s], a_idxr[d]) for s, d in transitions]

    N = len(actions)
    graph = ig.Graph(
        n=N,
        edges=edges,
        directed=True,
        vertex_attrs={
            "name":actions
        },
        edge_attrs={
            "weight":[transition_counts[t] for t in transitions] 
        }
    )

    keybind = keybinds[job_code]
    # layt = [[
    #         keys_to_phys_coords[keybind[a][-1]][0], 
    #         keys_to_phys_coords[keybind[a][-1]][1] * -1,
    #         key_to_z(keybind[a]),
    #     ] for a in actions
    # ]
    layt = graph.layout("kk", dim=3)

    Xn=[layt[k][0] for k in range(N)]# x-coordinates of nodes
    Yn=[layt[k][1] for k in range(N)]# y-coordinates
    Zn=[layt[k][2] for k in range(N)]# z-coordinates
    Xe=[]
    Ye=[]
    Ze=[]
    for e in edges:
        Xe+=[layt[e[0]][0],layt[e[1]][0], None]# x-coordinates of edge ends
        Ye+=[layt[e[0]][1],layt[e[1]][1], None]
        Ze+=[layt[e[0]][2],layt[e[1]][2], None]

    trace1=go.Scatter3d(
        x=Xe,
        y=Ye,
        z=Ze,
        mode='lines',
        line=dict(color='rgb(125,125,125)', width=1),
        hoverinfo='none'
    )

    grouper = groups[job_code]["class"]
    group_idxr = {g: i for i, g in enumerate(set(grouper.values()))}
    action_groups = [group_idxr[grouper[a]] for a in actions]
    
    trace2=go.Scatter3d(
        x=Xn,
        y=Yn,
        z=Zn,
        mode='markers',
        name='actors',
        marker=dict(
            symbol='circle',
            size=6,
            # color=[key_to_z(keybind[a]) for a in actions],
            color=action_groups,
            colorscale='Viridis',
            line=dict(color='rgb(50,50,50)', width=0.5)
        ),
        text=actions,
        hoverinfo='text'
    )

    axis=dict(showbackground=False,
        showline=False,
        zeroline=False,
        showgrid=False,
        showticklabels=False,
        title=''
    )

    layout = go.Layout(
        width=1000,
        height=1000,
        showlegend=True,
        scene=dict(
            xaxis=dict(axis),
            yaxis=dict(axis),
            zaxis=dict(axis),
        ),
        margin=dict(
            t=100
        ),
        hovermode='closest',
    )

    data=[trace1, trace2]
    fig=go.Figure(data=data, layout=layout)

    pio.write_html(fig, file="test-3d-graph.html")

if len(sys.argv) == 2:
    job_code = sys.argv[1].lower()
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
        exclude=["Medicated", "Sprint"] + limit_breaks + dashes
    )

    assert len(results.get_actions()) > 0

    # visualize_3d_network_from_results(results, job_code)

    visualize_network_from_results(results, f"{job_code}/{job_code}.html", job_code)

elif len(sys.argv) == 3:
    infile_path = sys.argv[1]
    log_id = os.path.splitext(infile_path)[0]
    job_id = sys.argv[2].lower()
    visualize_network_from_file(infile_path, f"{log_id}.html", job_id)
else:
    print("Incorrect number of arguments")
    exit()

