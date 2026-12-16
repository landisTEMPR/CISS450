"""
Propositional Logic
Y. Liow

USAGE:
    from PropLogic import *
    p = PropVar('p')
    q = PropVar('q')
    e1 = AND(p, q)
    a = ASSIGNMENT([p, TRUE])
    e2 = e1.subst(a)
    if (e2 == TRUE):
        print("true")
    else:
        print("not true")

Grammar of propositional sentence
---------------------------------
PropSentence -> Atom
              | ComplexSentence
Atom -> Constant
      | Variable
ComplexSentence -> PropSentence AND PropSentence
                 | PropSentence OR PropSentence
                 | NOT PropSentence
                 | PropSentence XOR PropSentence
                 | PropSentence IMPLIES PropSentence
                 | PropSentence IMPLIEDBY PropSentence
                 | PropSentence BICOND PropSentence

Two propositional sentences are "equal" in different ways:
- equal as expressions: P = P, P & Q = P AND Q. But P & Q is not Q & P
- equal as in "equivalent": e1 = e2 for all assignments, i.e., e1 <-> e2 is a tautology.
"""

import sys, copy
import itertools

class PropSentence:
    def __init__(self, name=None):
        self.name = name
    def __str__(self):
        return self.name
    def __repr__(self):
        return str(self.name)
    def __hash__(self):
        return hash(self.name)
    def __eq__(self, p):
        if not isinstance(p, PropSentence): return False    # e.g. P == None
        return self.name == p.name
    def subst(self, assignment):
        raise NotImplementedError
    def variables(self):
        raise NotImplementedError
    def simplify(self):
        raise NotImplementedError

class DuplicateAtomicSentence(BaseException):
    def __init__(self): BaseException.__init__(self)

class AtomicSentence(PropSentence):
    """
    WARNING: AtomicSentences are identified by their names.
    """
    atoms = {}
    def __init__(self, name):
        PropSentence.__init__(self, name)
        if name in AtomicSentence.atoms:
            print("AtomicSentence: WARNING! Duplicate AtomicSentence created with name %s" % name)
        else:
            AtomicSentence.atoms[name] = self
    def __del__(self):
        if self.name in AtomicSentence.atoms:
            del AtomicSentence.atoms[self.name]

def get_PropVar(s):
    if s not in AtomicSentence.atoms:
        P = PropVar(s)
    return AtomicSentence.atoms[s]

def get_PropVars(ss):
    return [get_PropVar(s) for s in ss]
            
class ComplexSentence(PropSentence):
    def __init__(self, opname, operands):
        assert len(operands) in [1, 2] # only unary and binary
        if len(operands) == 1:
            name = "(%s%s)" % (opname, operands[0])
        elif len(operands) == 2:
            name = "(%s %s %s)" % (operands[0], opname, operands[1])
        PropSentence.__init__(self, name=name)
        self.opname = opname
        self.operands = operands
    def __str__(self):
        return self.name
    def __repr__(self):
        return str(self)
    def __getitem__(self, i):
        return self.operands[i]
    def __setitem__(self, i, val): # WARNING: Dangerous
        self.operands[i] = val
    def variables(self):
        ret = set([])
        for op in self.operands:
            a = op.variables()
            ret |= a
        return ret
    def subst(self, assignment):
        # same operator (NOT, AND, OR, ...) with the operands substituted
        return self.__class__(*[op.subst(assignment) for op in self.operands])

class Constant(AtomicSentence):
    def __init__(self, name):
        AtomicSentence.__init__(self, name)
    def subst(self, assignment):
        return self
    def variables(self):
        return set([])
    def simplify(self):
        return self
    
TRUE = Constant("TRUE")
FALSE = Constant("FALSE")

class PropVar(AtomicSentence):
    def __init__(self, name):
        AtomicSentence.__init__(self, name)
    def variables(self):
        return set([self])
    def subst(self, assignment):
        if self in assignment:
            return assignment[self]
        else:
            return self
    def simplify(self):
        return self
    
class NOT(ComplexSentence):
    def __init__(self, x):
        ComplexSentence.__init__(self, '~', [x])
    def simplify(self):
        x = self[0]
        if x == TRUE:                 # ~TRUE = FALSE
            return FALSE
        elif x == FALSE:              # ~FALSE = TRUE
            return TRUE
        elif isinstance(x, NOT):      # ~(~P) = P
            return x[0].simplify()
        elif isinstance(x, AND):      # ~(P & Q) = ~P | ~Q (de Morgan)
            return OR(NOT(x[0]), NOT(x[1])).simplify()
        elif isinstance(x, OR):       # ~(P | Q) = ~P & ~Q (de Morgan)
            return AND(NOT(x[0]), NOT(x[1])).simplify()
        elif isinstance(x, PropVar):
            return self
        else:                         # ~(P -> Q) etc: remove -> first
            return NOT(x.simplify()).simplify()

class AND(ComplexSentence):
    def __init__(self, x, y):
        ComplexSentence.__init__(self, '&', [x, y])
    def subst(self, assignment):
        return AND(self[0].subst(assignment), self[1].subst(assignment))
    def simplify(self):
        left,right = self.operands
        if left == TRUE:              # TRUE & Q = Q
            return right.simplify()            
        elif left == FALSE:           # FALSE & Q = FALSE
            return FALSE            
        elif right == TRUE:           # P & TRUE = P
            return left.simplify()
        elif right == FALSE:          # P & FALSE = FALSE
            return FALSE
        elif left == right:           # P & P = P
            return left.simplify()
        elif isinstance(left, NOT) and left[0] == right:   # ~P & P = FALSE
            return FALSE
        elif isinstance(right, NOT) and right[0] == left:  # P & ~P = FALSE
            return FALSE
        else:
            left1 = left.simplify()
            right1 = right.simplify()
            if left == left1 and right == right1:
                return AND(left1, right1)
            else:
                return AND(left1, right1).simplify()
                
class OR(ComplexSentence):
    def __init__(self, x, y):
        ComplexSentence.__init__(self, '|', [x, y])
    def simplify(self):
        left,right = self.operands
        if left == TRUE:              # TRUE | Q = TRUE
            return TRUE
        elif left == FALSE:           # FALSE | Q = Q
            return right.simplify()
        elif right == TRUE:           # P | TRUE = TRUE
            return TRUE
        elif right == FALSE:          # P | FALSE = P
            return left.simplify()
        elif left == right:           # P | P = P
            return left.simplify()
        elif isinstance(left, NOT) and left[0] == right:   # ~P | P = TRUE
            return TRUE
        elif isinstance(right, NOT) and right[0] == left:  # P | ~P = TRUE
            return TRUE
        else:
            left1 = left.simplify()
            right1 = right.simplify()
            if left == left1 and right == right1:
                return OR(left1, right1)
            else:
                return OR(left1, right1).simplify()

class XOR(ComplexSentence):
    def __init__(self, x, y):
        ComplexSentence.__init__(self, '^', [x, y])
    def simplify(self):               # P ^ Q = (P & ~Q) | (~P & Q)
        P, Q = self.operands
        return OR(AND(P, NOT(Q)), AND(NOT(P), Q)).simplify()

class IMPLIES(ComplexSentence):
    def __init__(self, x, y):
        ComplexSentence.__init__(self, '->', [x, y])
    def simplify(self):               # P -> Q = ~P | Q
        P, Q = self.operands
        return OR(NOT(P), Q).simplify()

class IMPLIEDBY(ComplexSentence):
    def __init__(self, x, y):
        ComplexSentence.__init__(self, '<-', [x, y])
    def simplify(self):               # P <- Q = ~Q | P
        P, Q = self.operands
        return OR(NOT(Q), P).simplify()

class BICOND(ComplexSentence):
    def __init__(self, x, y):
        ComplexSentence.__init__(self, '<->', [x, y])
    def simplify(self):               # P <-> Q = (~P | Q) & (~Q | P)
        P, Q = self.operands
        return AND(OR(NOT(P), Q), OR(NOT(Q), P)).simplify()

#==============================================================================
# Various algorithms
#==============================================================================
def VARIABLES(expr):
    """ returns a set of propositional variables in the expr """
    assert isinstance(expr, PropSentence)
    e = copy.deepcopy(expr)
    return e.variables()

def LITERALS(expr):
    """ Returns list of unique literals in expr """
    ret = []
    todo = [expr]
    while len(todo) != 0:
        e = todo.pop()
        if is_LITERAL(e):
            if e not in ret: ret.append(e)
        elif isinstance(e, ComplexSentence):
            todo += e.operands[::-1]            # keep left-to-right order
    return ret

def ASSIGNMENT(xs):
    """ Creates a dictionary of (PropVar, Constant).
    xs is a list of (PropVar, Constant) or already a dictionary """
    if isinstance(xs, dict):
        for key in xs:
            if not isinstance(key, PropVar):
                raise ValueError("ASSIGNMENT ERROR: key %s is not PropVar" % key)
            if xs[key] not in [TRUE, FALSE]:
                raise ValueError("ASSIGNMENT ERROR: value %s is not TRUE/FALSE" % xs[key])
        d = xs
    else:
        d = {}
        for key, val in xs:
            if not isinstance(key, PropVar):
                raise ValueError("ASSIGNMENT ERROR: key %s is not PropVar" % key)
            if val not in [TRUE, FALSE]:
                raise ValueError("ASSIGNMENT ERROR: value %s is not TRUE/FALSE" % val)
            d[key] = val
    return d

def ASSIGNMENTS(vars_or_expr):
    """ A generator for all assignments given list/set of variables or an expr """
    if isinstance(vars_or_expr, PropSentence):
        vars = VARIABLES(vars_or_expr)
    elif isinstance(vars_or_expr, (list, set)) and \
         all(isinstance(x, PropVar) for x in vars_or_expr):
        vars = vars_or_expr
    else:
        raise ValueError("%s is not PropSentence and is not list of PropVars" % vars_or_expr)  
    n = len(vars)
    gen = itertools.product([TRUE, FALSE], repeat=n)
    for values in gen:
        vs = zip(vars, values)
        vs = list(vs)
        yield ASSIGNMENT(vs)

def SUBST(assignment, expr):
    """ Subtitutes values in assignment to expr. Does not simplify. """
    return expr.subst(assignment)

def SIMPLIFY(expr):
    """
    Simplify must also include removing XOR, ->, <-, <-> (i.e., replace by
    AND, OR, NOT).
    Also ~(P & Q) = ~P | ~Q and inverse (de Morgan)
    """
    return expr.simplify()

def EQUIVALENT(e1, e2):
    """ Returns TRUE iff expr1 and expr2 are equivalent (in the logic sense) """
    return IS_TAUTOLOGY(BICOND(e1, e2))

def SATISFIABLE(expr):
    """ Return TRUE if expr is satisfiable (in the logic sense) """
    for model in MODELS(expr):
        return True
    return False

def IS_TAUTOLOGY(expr):
    """ Return TRUE if expr is a tautology (in the logic sense) """
    for assignment in ASSIGNMENTS(VARIABLES(expr)):
        if expr.subst(assignment).simplify() != TRUE:
            return False
    return True
    
def MODELS(expr):
    """ Generator of assignments such that
    SIMPLIFY(SUBST(assignment, expr)) is TRUE"""
    vars_ = VARIABLES(expr)
    for assignment in ASSIGNMENTS(vars_):
        if expr.subst(assignment).simplify() == TRUE:
            yield assignment
        
def TT_ENTAILS(expr1, expr2):
    """
    Brute force entails.
    e1 entails e2 iff if M is a model for e1, then M is a model for e2
    (For PL_RESOLVE optimization, see KnowledgeBase class.)
    """
    for model in MODELS(expr1):
        if expr2.subst(model).simplify() != TRUE:
            return FALSE
    return TRUE

#==============================================================================
# CNF
#==============================================================================
def is_LITERAL(e):
    """ PropVar or NOT of a PropVar """
    if isinstance(e, PropVar): return True
    return isinstance(e, NOT) and isinstance(e[0], PropVar)

def AND_split(e):
    """ AND_split(P & (Q & (R | S))) returns [P, Q, R | S] """
    if isinstance(e, AND): return AND_split(e[0]) + AND_split(e[1])
    return [e]

def OR_split(e):
    """ OR_split(P | (Q | (R & S))) returns [P, Q, R & S] """
    if isinstance(e, OR): return OR_split(e[0]) + OR_split(e[1])
    return [e]

def is_CNF_clause(e):
    return all(is_LITERAL(t) for t in OR_split(e))

def is_CNF(e):
    return all(is_CNF_clause(c) for c in AND_split(e))

def CNF_to_list(e):
    """ CNF_to_list(P & (Q | R)) returns [[P], [Q, R]] """
    return [OR_split(c) for c in AND_split(e)]

def list_to_CNF(clauses):
    """ [[P], [Q, R]] -> P & (Q | R) """
    if len(clauses) == 0: return TRUE           # no clauses: nothing to satisfy
    ret = None
    for clause in clauses:
        c = clause[0]
        for t in clause[1:]: c = OR(c, t)
        if ret is None: ret = c
        else: ret = AND(ret, c)
    return ret

def complement(literal):
    if isinstance(literal, NOT): return literal[0]
    return NOT(literal)

def CNF(expr):
    """
    Returns a propositional sentence in CNF that is equivalent to expr.
    1. SIMPLIFY removes ^, ->, <-, <-> and pushes ~ next to the variables.
    2. TODO is a list of clauses (lists of OR terms), DONE are finished clauses.
       Take a clause. If a term is an AND, P | (Q & R) = (P | Q) & (P | R):
       replace the clause by the two new clauses and look at them again.
    3. Repeated literals are removed, a clause with P and ~P is TRUE (dropped).
    """
    e = SIMPLIFY(expr)
    if e == TRUE or e == FALSE: return e

    todo = [[c] for c in AND_split(e)]
    done = []
    while len(todo) != 0:
        terms = []
        for t in todo.pop(0):
            terms += OR_split(t)
        ands = [t for t in terms if isinstance(t, AND)]
        if len(ands) != 0:
            a = ands[0]
            rest = [t for t in terms if t is not a]
            todo = [rest + [a[0]], rest + [a[1]]] + todo
            continue
        clause = []
        for t in terms:
            if t not in clause: clause.append(t)                # P | P = P
        if any(complement(t) in clause for t in clause): continue  # P | ~P = TRUE
        if clause not in done: done.append(clause)
    return list_to_CNF(done)

#==============================================================================
# Knowledge base with propositional logic resolution
#==============================================================================
def PL_RESOLVE(c1, c2):
    """ All resolvents of clauses c1, c2 (frozensets of literals) """
    ret = []
    for x in c1:
        if complement(x) in c2:
            r = (c1 - frozenset([x])) | (c2 - frozenset([complement(x)]))
            if any(complement(t) in r for t in r): continue    # always TRUE: useless
            ret.append(frozenset(r))
    return ret

def clauses_of(e):
    """ CNF of e as a set of frozensets of literals """
    e = CNF(e)
    if e == TRUE: return set()
    if e == FALSE: return set([frozenset()])   # empty clause
    return set([frozenset(c) for c in CNF_to_list(e)])

class KnowledgeBase:
    def __init__(self):
        self.sentences = []
        self.clauses = set()
    def tell(self, e):
        self.sentences.append(e)
        self.clauses |= clauses_of(e)
    def ask(self, e):
        """
        Use propositional logic resolution.
        KB entails e iff KB & ~e is unsatisfiable, i.e., resolution gets the
        empty clause.
        """
        clauses = self.clauses | clauses_of(NOT(e))
        if frozenset() in clauses: return TRUE
        new = set()
        while 1:
            cs = list(clauses)
            for i in range(len(cs)):
                for j in range(i + 1, len(cs)):
                    for r in PL_RESOLVE(cs[i], cs[j]):
                        if len(r) == 0: return TRUE
                        new.add(r)
            if new.issubset(clauses): return FALSE
            clauses |= new

if __name__ == '__main__':
    P, Q, R, S, T = get_PropVars(['P', 'Q', 'R', 'S', 'T'])
    e = AND(OR(OR(P, Q), R), AND(OR(Q, AND(NOT(R), S)), T))
    print(CNF(e))
    print(CNF_to_list(CNF(e)))
    print(EQUIVALENT(e, CNF(e)))

    kb = KnowledgeBase()
    kb.tell(IMPLIES(P, Q))
    kb.tell(P)
    print(kb.ask(Q))                            # TRUE (modus ponens)
    print(kb.ask(R))                            # FALSE
