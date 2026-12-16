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


if __name__ == '__main__':
    p = NPuzzleProblem(3, ('0','1','2','3','4','5','6',' ','7'))
    s = p.get_initial_state()
    print(p.actions(s))                         # ['N', 'E', 'W']
    print(p.result(s, 'E'))
    print(p.goal_test(p.result(s, 'E')))        # True
