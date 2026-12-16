# ===========================
# File : SimpleReflexVacuumCleanerRobotBrain.py
# Author : Brysen Landis
# ===========================

import sys
sys.path.append('../../')
sys.path.append('../../brain')
from brain.Brain import Brain

class SimpleReflexVacuumCleanerRobotBrain(Brain):
    def __init__(self):
        Brain.__init__(self)
    def run(self, percept):
        if percept['room_status'] == 'Dirty': return 'Suck'
        elif percept['location'] == 'A': return 'Right'
        else: return 'Left'
    def __str__(self):
        return "<SimpleReflexVacuumCleanerRobotBrain %s>" % id(self)

if __name__ == '__main__':
    brain = SimpleReflexVacuumCleanerRobotBrain()
    print(brain.run({'room_status': 'Dirty', 'location': 'A'}))   # Suck
    print(brain.run({'room_status': 'Clean', 'location': 'A'}))   # Right
    print(brain.run({'room_status': 'Clean', 'location': 'B'}))   # Left
