# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================

from Problem import NPuzzleProblem, GBFSProblem, AStarProblem
from Fringe import FSStack, FSQueue, UCSFringe, DLSStack
from ClosedList import SetClosedList, DepthClosedList
from graph_search import graph_search, iddfs

def parse(s):
    # "0,1,2,3,4,5,6, ,7" -> ('0','1','2','3','4','5','6',' ','7')
    ret = []
    for x in s.split(','):
        x = x.strip()
        if x == '': x = ' '
        ret.append(x)
    return tuple(ret)

if __name__ == '__main__':
    n = int(input("size: "))
    initial_state = parse(input("initial: "))
    search = input("bfs or dfs or ucs or iddfs or gbfs or astar: ")

    step_costs = None
    if search in ('ucs', 'astar'):
        N, S, E, W = [int(_) for _ in input("step costs: ").split()]
        step_costs = {'N': N, 'S': S, 'E': E, 'W': W}

    ProblemClass = {'gbfs': GBFSProblem, 'astar': AStarProblem}.get(search, NPuzzleProblem)
    problem = ProblemClass(n=n, initial_state=initial_state, step_costs=step_costs)
    closed_list = SetClosedList()
    search_function = graph_search
    if search == 'bfs':
        fringe = FSQueue()
    elif search == 'dfs':
        fringe = FSStack()
    elif search in ('ucs', 'gbfs', 'astar'):
        fringe = UCSFringe()            # priority queue on f_cost
    elif search == 'iddfs':
        fringe = DLSStack()
        closed_list = DepthClosedList()
        search_function = iddfs
    else:
        raise Exception('invalid search')

    solution = search_function(problem=problem,
                               fringe=fringe,
                               closed_list=closed_list)

    print("solution: %s" % solution)
    if solution == None: print("len(solution): 0")
    else: print("len(solution): %s" % len(solution))
    print("len(closed_list): %s" % len(closed_list))
    print("len(fringe): %s" % len(fringe))

    if solution:
        from animation import draw              # imported here so the window opens after the output
        mat = [list(initial_state[r * n:(r + 1) * n]) for r in range(n)]
        draw(mat=mat, solution=solution, prompt=False)
