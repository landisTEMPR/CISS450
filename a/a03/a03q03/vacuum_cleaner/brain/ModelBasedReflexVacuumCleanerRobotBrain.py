# ===========================
# File : ModelBasedReflexVacuumCleanerRobotBrain.py
# Author : Brysen Landis
# ===========================

import sys
sys.path.append('../../')
sys.path.append('../../brain')
from brain.Brain import Brain

# memory i is the direction the robot is sweeping: 0 = Left, 1 = Right
# model: rooms are in a line A B C D, so sweep to one wall then the other
class ModelBasedReflexVacuumCleanerRobotBrain(Brain):
    def __init__(self):
        Brain.__init__(self)
        self.i = 0
    def run(self, percept):
        if percept['room_status'] == 'Dirty': return 'Suck'
        if percept['location'] == 'A': self.i = 1     # hit left wall, turn around
        elif percept['location'] == 'D': self.i = 0   # hit right wall, turn around
        if self.i == 1: return 'Right'
        else: return 'Left'
    def __str__(self):
        return "<ModelBasedReflexVacuumCleanerRobotBrain %s i=%s>" % (id(self), self.i)

if __name__ == '__main__':
    brain = ModelBasedReflexVacuumCleanerRobotBrain()
    print(brain.run({'room_status': 'Clean', 'location': 'C'}))   # Left
    print(brain.run({'room_status': 'Clean', 'location': 'A'}))   # Right
    print(brain.run({'room_status': 'Dirty', 'location': 'B'}))   # Suck
    print(brain.run({'room_status': 'Clean', 'location': 'B'}))   # Right
    print(brain.run({'room_status': 'Clean', 'location': 'D'}))   # Left
