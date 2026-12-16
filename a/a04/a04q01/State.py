class State:
    def __init__(self):
        pass

class MazeState(State):
    def __init__(self, rc=(0, 0)):              # states are just (r, c) tuples in main.py
        State.__init__(self)
        self.value = rc

    def __hash__(self):
        return self.value[0] * 1000 + self.value[1]
