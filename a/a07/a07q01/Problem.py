"""
MazeProblem is a subclass of Problem.The following methods of MazeProblem must tbe implemented:
- goal_test(self, state)
- actions(self, state)
- result(self, state, action)
- successors(self, state)
    
"""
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


class MazeProblem(Problem):

    def __init__(self,
                 maze=None,
                 initial_state=None,
                 goal_states=None,
                 costs=None):
        Problem.__init__(self, initial_state)
        self.maze = maze
        self.goal_states = goal_states
        if costs == None: costs = {}
        self.costs = costs                      # dangerous rooms: (r, c) -> cost

    def cost(self, state, action):
        # cost of an action is the cost of the room it lands in
        return self.costs.get(self.result(state, action), 1)

    def goal_test(self, state):
        return state in self.goal_states
                 
    def actions(self, state):
        return self.maze.get_directions(state)

    def result(self, state, action):
        return self.maze.get_adj_tuple(state, action)

    def successors(self, state):
        dirs = self.actions(state)
        return [(d, self.result(state, d)) for d in dirs]

    def h(self, state):
        # Euclidean distance to the nearest goal
        r, c = state
        return min(((r - r1) ** 2 + (c - c1) ** 2) ** 0.5 for (r1, c1) in self.goal_states)


class GBFSProblem(MazeProblem):
    """ Greedy best first search: priority is the heuristic only """
    def f_cost(self, state, path_cost):
        return self.h(state)


class AStarProblem(MazeProblem):
    """ A* search: priority is path cost + heuristic """
    def f_cost(self, state, path_cost):
        return path_cost + self.h(state)

