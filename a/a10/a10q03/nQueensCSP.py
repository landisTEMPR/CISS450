from CSP import CSP

class nQueensCSP(CSP):

    def __init__(self,
                 n=None,
                 vars=None, dom=None, constraint=None):
        """
        construct vars, dom, constraints and then call parent class constructor

        variables: q0, q1, ..., q(n-1) where qi is the row of the queen in column i
        domain:    0, 1, ..., n-1
        constraint between qi and qj (i < j): not the same row and not the
                   same diagonal
        """
        if vars == None or dom == None or constraint == None:
            n = int(n)
            vars = ['q%s' % i for i in range(n)]
            dom = dict([(X, list(range(n))) for X in vars])
            constraint = {}
            for i in range(n):
                for j in range(i + 1, n):
                    c = 'q%s != q%s and abs(q%s - q%s) != %s' % (i, j, i, j, j - i)
                    constraint[frozenset(['q%s' % i, 'q%s' % j])] = c
        else:
            n = len(vars)
        CSP.__init__(self,
                     vars=vars,
                     dom=dom,
                     constraint=constraint)
        self.n = n

    def goal_test(self, assignment):
        return len(assignment) == self.n


if __name__ == '__main__':
    print("Testing ...")
    csp = nQueensCSP(4)
    print(csp)
