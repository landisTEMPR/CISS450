# ===========================
# File : graph_search.py
# Author : Brysen Landis
# ===========================

from SearchNode import SearchNode

RED = (255, 0, 0)       # closed list
BLUE = (0, 0, 255)      # fringe
GREEN = (0, 255, 0)     # initial and goal states

#==============================================================================
# GRAPH_SEARCH (late version: goal test when a node is taken out of the fringe)
#
# The fringe and closed list must be drawn while the thinking takes place.
# There must be NO console printing in this python file.
#==============================================================================
def graph_search(problem=None,
                 Node=None,
                 fringe=None,
                 closed_list=None,
                 view0=None,
                 ):
    if Node == None: Node = SearchNode

    initial_state = problem.get_initial_state()
    fringe.put(Node(initial_state))
    if view0: draw(view0, problem, [initial_state], BLUE)

    while len(fringe) != 0:
        node = fringe.get()
        if problem.goal_test(node.state):
            return node.solution()
        closed_list.put(node.state)

        children = []
        for (action, state) in problem.successors(node.state):
            cost = node.path_cost + problem.cost(node.state, action)
            child = Node(state, node, action, cost)
            if state in closed_list or child in fringe: continue
            fringe.put(child)
            children.append(child)

        if view0:
            draw(view0, problem, [node.state], RED)
            draw(view0, problem, [c.state for c in children], BLUE)
            for c in children:
                view0['edgeview'].add((node.state, c.state))
            view0.run()

    return None # None is used to indicate no solution

def draw(view0, problem, states, color):
    background = view0['maze'].background
    for state in states:
        background[state] = color
    background[problem.get_initial_state()] = GREEN
    for state in problem.goal_states:
        background[state] = GREEN
