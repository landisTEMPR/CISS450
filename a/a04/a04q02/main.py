# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================

from Problem import NPuzzleProblem
from Fringe import FSStack, FSQueue
from ClosedList import SetClosedList
from graph_search import graph_search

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
    search = input("bfs or dfs: ")

    problem = NPuzzleProblem(n=n, initial_state=initial_state)
    if search == 'bfs':
        fringe = FSQueue()
    elif search == 'dfs':
        fringe = FSStack()
    else:
        raise Exception('invalid search')

    closed_list = SetClosedList()
    solution = graph_search(problem=problem,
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
