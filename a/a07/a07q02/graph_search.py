# ===========================
# File : graph_search.py
# Author : Brysen Landis
# ===========================

from SearchNode import SearchNode

RED = (255, 0, 0)       # closed list
BLUE = (0, 0, 255)      # fringe
GREEN = (0, 255, 0)     # initial and goal states
YELLOW = (255, 255, 0)  # dangerous rooms (ucs)

#==============================================================================
# GRAPH_SEARCH (late version: goal test when a node is taken out of the fringe)
#
# Works for bfs (FSQueue), dfs (FSStack), and ucs, gbfs, astar (UCSFringe:
# a priority queue on node.priority() = f_cost; the problem computes f_cost). The fringe
# decides what happens to a repeated state: FSQueue/FSStack reject it, the
# UCSFringe keeps the one with the smaller path cost.
#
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
            if state in closed_list: continue
            cost = node.path_cost + problem.cost(node.state, action)
            child = Node(state, node, action, cost,
                         f_cost=problem.f_cost(state, cost))
            if fringe.put(child): children.append(child)

        if view0:
            draw(view0, problem, [node.state], RED)
            draw(view0, problem, [c.state for c in children], BLUE)
            for c in children:
                view0['edgeview'].add((node.state, c.state))
            view0.run()

    return None # None is used to indicate no solution


#==============================================================================
# ITERATIVE DEEPENING DFS
#
# Depth limited (late) graph search with limit = 0, 1, 2, ... The fringe is a
# DLSStack and the closed list is a DepthClosedList (state -> depth expanded).
# Stops with None when a whole pass finishes without hitting the limit.
#==============================================================================
def iddfs(problem=None,
          Node=None,
          fringe=None,
          closed_list=None,
          view0=None,
          ):
    if Node == None: Node = SearchNode
    limit = 0
    while 1:
        fringe.clear()
        closed_list.clear()
        if view0:
            view0['maze'].background.clear()
            view0['edgeview'].edges = []
        solution, cutoff = depth_limited_search(problem, Node, fringe,
                                                closed_list, view0, limit)
        if solution != None: return solution
        if not cutoff: return None
        limit += 1

def depth_limited_search(problem, Node, fringe, closed_list, view0, limit):
    initial_state = problem.get_initial_state()
    fringe.put(Node(initial_state))
    cutoff = False

    while len(fringe) != 0:
        node = fringe.get()
        d = closed_list.depth(node.state)
        if d != None and d <= node.depth: continue  # already expanded by a path this short
        if problem.goal_test(node.state):
            return node.solution(), cutoff
        closed_list.put(node.state, node.depth)
        if node.depth == limit:
            cutoff = True                       # don't go deeper this pass
            continue

        children = []
        for (action, state) in problem.successors(node.state):
            d = closed_list.depth(state)
            if d != None and d <= node.depth + 1: continue
            cost = node.path_cost + problem.cost(node.state, action)
            child = Node(state, node, action, cost,
                         f_cost=problem.f_cost(state, cost))
            if fringe.put(child): children.append(child)

        if view0:
            draw(view0, problem, [node.state], RED)
            draw(view0, problem, [c.state for c in children], BLUE)
            for c in children:
                view0['edgeview'].add((node.state, c.state))
            view0.run()

    return None, cutoff

#==============================================================================
# BACKTRACKING SEARCH (bts) without recursion
#
# Late graph search with a BTSFringe: each get() generates ONE successor of
# the node on top of the stack (or backtracks), so siblings are never in the
# fringe at the same time. Successors already in the closed list or on the
# stack are not generated.
#==============================================================================
def bts(problem=None,
        Node=None,
        fringe=None,
        closed_list=None,
        view0=None,
        ):
    if Node == None: Node = SearchNode
    fringe.Node = Node
    fringe.skip = lambda state: state in closed_list
    initial_state = problem.get_initial_state()
    fringe.put(Node(initial_state))
    if view0: draw(view0, problem, [initial_state], BLUE)
    while len(fringe) != 0:
        node = fringe.get()
        if node == None: break                  # everything was backtracked
        if problem.goal_test(node.state):
            return node.solution()
        closed_list.put(node.state)
        if view0:
            draw(view0, problem, [node.state], RED)
            if node.parent != None:
                view0['edgeview'].add((node.parent.state, node.state))
            view0.run()
    return None # None is used to indicate no solution

def draw(view0, problem, states, color):
    background = view0['maze'].background
    for state in states:
        background[state] = color
    for state in problem.costs:                 # dangerous rooms stay yellow
        background[state] = YELLOW
    background[problem.get_initial_state()] = GREEN
    for state in problem.goal_states:
        background[state] = GREEN
