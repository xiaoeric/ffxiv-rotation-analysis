from transitions.extensions import GraphMachine
from utils import read_file, process_log

infile_path = "2kKbnA6yDCXFQ3tL_36.txt"
outfile_path = "2kKbnA6yDCXFQ3tL_36_graph.png"

def create_graph(states, transition_counts, outfile):
    machine = GraphMachine(states=states)

    for transition in transition_counts:
        count = transition_counts[transition]
        src, dst = transition
        machine.add_transition(trigger=str(count), source=src, dest=dst)
    
    machine.get_combined_graph().draw(outfile, prog='dot')

def create_graph_from_log(infile, outfile):
    print(f"Reading {infile}...")
    log = read_file(infile)
    print(f"Processing {infile}")
    states, transitions = process_log(log)
    print(f"Creating graph, writing to {outfile}")
    create_graph(states, transitions, outfile)

create_graph_from_log(infile_path, outfile_path)