'''
Variable:
    A string.

Value:
    A string or int or float.

Domain:
    A list of values.
    In a CSP object, self.dom is a dictionary.
    For instance self.dom['A'] is a set of values for variable 'A'.
    
Constraint:
    A constraint is a string, a Python boolean expr, example "A != B".
    In a CSP object, self.constraint is a dictionary.
    self.constraint[X] is a constraint where X is a frozenset. For instance
    self.constraint[frozenset(['A', 'B'])] = "A != B".

    It is assumed that for each collection of variables, there is only
    one constraint. This is not an issue since two constraint "A < B" and
    "B < 2 * A" can be combined into "A < B and B < 2 * A".
    
    We are "cheating here" since our constraints are easy enough that
    Python expressions as strings is sufficient since Python can evaluate
    Python string expressions. (For any other "usual" programming language,
    the constraints are any propositional formulas or predicates, and
    we would have to use a logic library that allows creation of
    propositional variables, compound propositions, substitutions,
    evaluations, etc.)

Assignment:
    List of (variable, value). For instance ("X", 1) represents the assignment
    X = 1.

The CSP backtrack search assumes that the constraints are all unary or
binary. (This is not a serious limitation - see lecture notes.)

Example: Graph coloring.

    A
   /|
  B-C-D
  |
  E

A,B,C,D,E = 'A','B','C','D','E'
r,g,b,y = 'r','g','b','y'

csp = CSP(vars = [A, B, C, D, E],
          dom = {A: [r,g,b,y],
                 B: [r,g,b,y],
                 C: [r,g,b,y],
                 D: [r,g,b,y],
                 E: [r,g,b,y],
                 },
          constraint = {frozenset([A]): 'A == "r"',
                        frozenset([B]): 'B != "r"',
                        frozenset([A,B]): 'A != B',
                        frozenset([A,C]): 'A != C',
                        frozenset([B,C]): 'B != C',
                        frozenset([B,E]): 'B != E',
                        frozenset([C,D]): 'C != D',
                        },
          )
'''
    
import copy
import collections
from csp_util import *

class CSP:

    def __init__(self,
                 vars=None,
                 dom=None,
                 constraint=None):
        self.vars = vars
        self.dom = dom
        self.constraint = constraint
        self.neighbors = dict([(X, set([])) for X in self.vars])
        for key in self.constraint.keys():
            for X in key:
                self.neighbors[X] |= key - frozenset([X])
        self.assigned = {}                      # variables already removed: X -> x

    #==========================================================================
    # Assigning X = x: new CSP without X (X's value is kept in assigned, so
    # constraints with X act like X was replaced by x)
    #==========================================================================
    def assign(self, X, x):
        new_csp = copy.copy(self)               # same class (SudokuCSP, nQueensCSP, ...)
        new_csp.vars = [v for v in self.vars if v != X]
        new_csp.dom = dict([(k, v[:]) for k, v in self.dom.items() if k != X])
        new_csp.assigned = dict(self.assigned)
        new_csp.assigned[X] = x
        return new_csp

    def consistent(self, X, x):
        """ True iff X = x does not break a constraint with assigned variables """
        c = self.constraint.get(frozenset([X]))
        if c != None and not evaluate(c, [(X, x)]): return False
        for Y in self.neighbors[X]:
            if Y in self.assigned:
                c = self.constraint[frozenset([X, Y])]
                if not evaluate(c, [(X, x), (Y, self.assigned[Y])]): return False
        return True

    def unassigned_neighbors(self, X):
        return [Y for Y in sorted(self.neighbors[X]) if Y in self.dom]

    #==========================================================================
    # Forward checking: X was just assigned. Remove values of the unassigned
    # neighbors Y that conflict with X = x.
    #==========================================================================
    def forward_check(self, X):
        x = self.assigned[X]
        for Y in self.unassigned_neighbors(X):
            c = self.constraint[frozenset([X, Y])]
            self.dom[Y] = [y for y in self.dom[Y] if evaluate(c, [(X, x), (Y, y)])]
            if len(self.dom[Y]) == 0: return False
        return True

    #==========================================================================
    # Node consistency
    #==========================================================================
    def node_consistency_check(self, var=None):
        if var == None:
            vars = self.vars
        else:
            if var not in self.vars:
                raise ValueError("%s is not in self.vars" % var)
            vars = [var]
        for var in vars:
            c = self.constraint.get(frozenset([var]))
            if c != None:
                self.dom[var] = [x for x in self.dom[var] if evaluate(c, [(var, x)])]
            if len(self.dom[var]) == 0: return False
        return True

    #==========================================================================
    # Arc consistency
    #==========================================================================
    def arc_consistency_check(self, arc):
        """ (X, Y) arc consistency. Returns True iff the domain of X shrinks """
        (X, Y) = arc
        c = self.constraint.get(frozenset([X, Y]))
        if c == None: return False
        old = self.dom[X]
        self.dom[X] = [x for x in old \
                       if any(evaluate(c, [(X, x), (Y, y)]) for y in self.dom[Y])]
        return len(self.dom[X]) < len(old)

    def ac3(self, arcs=None):
        if arcs == None:
            arcs = [(X, Y) for X in self.vars for Y in self.unassigned_neighbors(X)]
        queue = collections.deque(arcs)
        inqueue = set(arcs)
        while len(queue) != 0:
            arc = queue.popleft()
            inqueue.remove(arc)
            (X, Y) = arc
            if self.arc_consistency_check(arc):
                if len(self.dom[X]) == 0:
                    return False
                for Z in self.unassigned_neighbors(X):
                    if Z != Y and (Z, X) not in inqueue:
                        queue.append((Z, X))
                        inqueue.add((Z, X))
        return True

    #==========================================================================
    # Variable selection (MRV, then max degree, then sorted order)
    #==========================================================================
    def degree(self, X):
        """
        Number of constraints with X in the CSP where the assigned variables
        are replaced by their values: one per unassigned neighbor, plus one
        unary constraint if X has one (given value or assigned neighbor).
        """
        d = len(self.unassigned_neighbors(X))
        if frozenset([X]) in self.constraint or \
               any(Y in self.assigned for Y in self.neighbors[X]):
            d += 1
        return d

    def vars_with_mrv(self, vars=None):
        if vars == None: vars = self.vars
        m = min([len(self.dom[X]) for X in vars])
        return [X for X in vars if len(self.dom[X]) == m]

    def vars_with_max_degree(self, vars=None):
        if vars == None: vars = self.vars
        degree = dict([(X, self.degree(X)) for X in vars])
        m = max(degree.values())
        return [X for X in vars if degree[X] == m]

    def select_var(self, option=None):
        if option != None and option.get('var_selection') == 'MRV-MD':
            return sorted(self.vars_with_max_degree(self.vars_with_mrv()))[0]
        return self.vars[0]

    #==========================================================================
    # Value selection (LCV, then python ordering)
    #==========================================================================
    def ordered_dom(self, X, option=None):
        if option == None or option.get('val_selection') != 'LCV':
            return self.dom[X][:]
        xs = []
        for x in self.dom[X]:
            count = 0                           # values removed from the neighbors
            for Y in self.unassigned_neighbors(X):
                c = self.constraint[frozenset([X, Y])]
                for y in self.dom[Y]:
                    if not evaluate(c, [(X, x), (Y, y)]): count += 1
            xs.append((count, x))
        return [x for (count, x) in sorted(xs)]

    def __repr__(self):
        d = '\n'.join(["    %s: %s" % (v, self.dom[v]) \
                       for v in self.vars])
        c = '\n'.join(["    %s: (%s)" % (str(sorted(list(k))).replace('[','{').replace(']','}'),
                                         v) \
                       for k, v in sorted(self.constraint.items())])
        return r'''<CSP
  vars: %s
  dom:
%s
  constraints:
%s
>''' % (self.vars, d, c)


if __name__ == '__main__':
    A,B,C,D,E = 'A','B','C','D','E'
    r,g,b,y = 'r','g','b','y'
    colors = [r,g,y,b]
    
    csp = CSP(vars = [A, B, C, D, E],
              dom = {A: [r,g,b,y],
                     B: [r,g,b,y],
                     C: [r,g,b,y],
                     D: [r,g,b,y],
                     E: [r,g,b,y],
              },
              constraint = {frozenset([A]): 'A == "r"',
                            frozenset([B]): 'B != "r"',
                            frozenset([A,B]): 'A != B',
                            frozenset([A,C]): 'A != C',
                            frozenset([B,C]): 'B != C',
                            frozenset([B,E]): 'B != E',
                            frozenset([C,D]): 'C != D',
              },
    )
    print(csp)

