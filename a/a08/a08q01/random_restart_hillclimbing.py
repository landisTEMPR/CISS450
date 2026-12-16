import random
from hillclimbing import hillclimbing

class Random_Restart_Hillclimbing:
    def __init__(self):
        self.prev_points = None
        self.successor_method = 'p2'
    def __call__(self,
                 obj, points):
        new_points = hillclimbing(obj, points, self.successor_method)
        if not isinstance(new_points, bool):
            return new_points                   # hill climbing improved the path

        # stuck: remember the best path so far, then restart from a random path
        if self.prev_points == None or obj(points) < obj(self.prev_points):
            self.prev_points = points[:]
        points = points[:]
        random.shuffle(points)
        return points

    def final(self, obj, points):
        if self.prev_points == None: return points
        if obj(points) < obj(self.prev_points):
            return points
        else:
            return self.prev_points

random_restart_hillclimbing = Random_Restart_Hillclimbing()
