from data import rotations, actions
# from transitions import Machine
from transitions.extensions import GraphMachine

rot = rotations["whm"]["rotation_single"]
rename = actions["whm"]

transition_counts = {}
for i in range(len(rot)-1):
    transition = (rot[i], rot[i+1])
    if transition not in transition_counts:
        transition_counts[transition] = 1
    else:
        transition_counts[transition] += 1

class WHMRotation(object):

    states = list(actions["whm"].values())

    def __init__(self):
        self.machine = GraphMachine(
            model=self, 
            states=WHMRotation.states, 
            initial=rename[rot[0]],
        )

        for transition in transition_counts:
            count = transition_counts[transition]
            src, dst = transition
            self.machine.add_transition(trigger=str(count), source=rename[src], dest=rename[dst])

m = WHMRotation()
m.machine.get_combined_graph().draw('graph.png', prog='dot')