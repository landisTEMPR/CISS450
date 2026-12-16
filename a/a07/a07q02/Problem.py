# ===========================
# File : Problem.py
# Author : Brysen Landis
# ===========================

class Problem(object):

    def __init__(self,
                 initial_state):
        self.initial_state = initial_state

    def get_initial_state(self):
        return self.initial_state

    def goal_test(self, state):
        raise NotImplementedError

    def actions(self, state):
        raise NotImplementedError

    def result(self, state, action):
        raise NotImplementedError

    def successors(self, state):
        raise NotImplementedError

    def cost(self, state, action):
        return 1

    def h(self, state):
        """ Heuristic: estimated cost from state to a goal """
        return 0

    def f_cost(self, state, path_cost):
        """ Priority of a search node (ucs: the path cost) """
        return path_cost


# state: tuple of the n*n tiles read row by row, ' ' is the blank
#        e.g. ('0','1','2','3','4','5','6',' ','7')
# action: direction the blank moves ('N', 'S', 'E', 'W')
class NPuzzleProblem(Problem):

    def __init__(self, n=3, initial_state=None, step_costs=None):
        Problem.__init__(self, initial_state)
        self.n = n
        self.goal_states = [tuple([str(_) for _ in range(n * n - 1)] + [' '])]
        if step_costs == None: step_costs = {'N': 1, 'S': 1, 'E': 1, 'W': 1}
        self.step_costs = step_costs
        self.costs = {}                         # no dangerous rooms here (used by draw)

    def cost(self, state, action):
        return self.step_costs[action]

    def goal_test(self, state):
        return state in self.goal_states

    def actions(self, state):
        n = self.n
        i = state.index(' ')
        r, c = i // n, i % n
        ret = []                                # MUST be in the order N, S, E, W
        if r > 0: ret.append('N')
        if r < n - 1: ret.append('S')
        if c < n - 1: ret.append('E')
        if c > 0: ret.append('W')
        return ret

    def result(self, state, action):
        n = self.n
        i = state.index(' ')
        if action == 'N': j = i - n
        elif action == 'S': j = i + n
        elif action == 'E': j = i + 1
        else: j = i - 1
        s = list(state)
        s[i], s[j] = s[j], s[i]                 # slide tile j into the blank
        return tuple(s)

    def successors(self, state):
        return [(a, self.result(state, a)) for a in self.actions(state)]

    def h(self, state):
        # sum over all tiles (not the blank) of the Manhattan distance from
        # the tile to its right place
        n = self.n
        goal = self.goal_states[0]
        if not hasattr(self, 'goal_index'):
            self.goal_index = {tile: i for i, tile in enumerate(goal)}
        total = 0
        for i, tile in enumerate(state):
            if tile == ' ': continue
            j = self.goal_index[tile]
            total += abs(i // n - j // n) + abs(i % n - j % n)
        return total


class GBFSProblem(NPuzzleProblem):
    """ Greedy best first search: priority is the heuristic only """
    def f_cost(self, state, path_cost):
        return self.h(state)


class AStarProblem(NPuzzleProblem):
    """ A* search: priority is path cost + heuristic """
    def f_cost(self, state, path_cost):
        return path_cost + self.h(state)


if __name__ == '__main__':
    p = NPuzzleProblem(3, ('0','1','2','3','4','5','6',' ','7'))
    s = p.get_initial_state()
    print(p.actions(s))                         # ['N', 'E', 'W']
    print(p.result(s, 'E'))
    print(p.goal_test(p.result(s, 'E')))        # True
