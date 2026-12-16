"""
Backtracking search.with tree pruning and heuristic
- Uses backtracking tree search (i.e., no closed list).
- A state is a partial and consistent assignment.
- An action is adding an assignment of for form X = x to assignment. This
  involves:
  - Choosing a variable X
  - Choosing a value x in the domain of X

Pruning:
  - FC = Forward checking
  - NC = Node consistency checking
  - AC = Arc consistency checking
NC and AC is used as processing before the BT search.
During the BT search, once a (X, x) is added to the assignment,
  - FC is executed
  - NC is executed
  - AC using MAC (specifically AC3) is executed

Heuristic:
  - For choosing a variable:
      - MRV = minimum remaining value heuristic
      - MD = maximum degree heuristic
    MRV is used first and MD is used as tie-breaker.
    If there are ties after MRV-MD is used, then the ties are sorted and
    the first is selected.
  - For choosing a value (for a variable):
      - LCV = least constraining value
    The domain of variable is sorted by LCV (and then by the value).

USAGE
-----
bt2_helper(csp, assignment, view=None, option=None)
bt2(csp, assignment, view=None, option=None)

- csp: CSP object
- view; For visualization during search
- option is a dictionary for turning on/off pruning and heuristics
  - option['FC'] = True/False
  - option['NC'] = True/False
  - option['AC'] = True/False
  - option['var_selection'] = 'MRV-MD' or None
  - option['val_selection'] = 'LCV' or None
"""

def bt2_helper(csp, assignment, view=None, option=None):
    if option == None: option = {}

    if csp.goal_test(assignment):
        return True

    #==========================================================================
    # Select variable X from csp.
    #==========================================================================
    X = csp.select_var(option)

    for x in csp.ordered_dom(X, option):

        # X = x must not break a constraint with the variables already assigned
        # (FC/NC/AC can be turned off so this check is still needed)
        if not csp.consistent(X, x): continue

        #======================================================================
        # Select value x and add (X, x) to assignment to get new_assignment.
        #======================================================================
        assignment.append((X, x))

        #======================================================================
        # Display new assignment
        #======================================================================
        if view: view.run(csp, assignment)

        #======================================================================
        # Forward checking
        # Form new_csp with X removed from csp.
        #======================================================================
        new_csp = csp.assign(X, x)
        affected = new_csp.unassigned_neighbors(X)
        if option.get('FC') and not new_csp.forward_check(X):
            assignment.pop()
            continue

        #======================================================================
        # NC on Y for Y affected by X.
        # If NC fails, remove (X, x) from assignment and continue to the next
        # iteration of the for loop.
        #======================================================================
        if option.get('NC') and \
               not all(new_csp.node_consistency_check(Y) for Y in affected):
            assignment.pop()
            continue

        #======================================================================
        # AC on Y for Y affected by X.
        # If AC fails, remove (X, x) from assignment and continue to the next
        # iteration of the for loop.
        #======================================================================
        if option.get('AC'):
            arcs = [(Z, Y) for Y in affected for Z in new_csp.unassigned_neighbors(Y)]
            if not new_csp.ac3(arcs):
                assignment.pop()
                continue

        #======================================================================
        # Make recursive call bt2_helper with new_csp.
        # If return is True, return True.
        # Otherwise, remove (X, x) from assignment and continue to the next
        # iteration of the for loop.
        #======================================================================
        if bt2_helper(new_csp, assignment, view=view, option=option):
            return True
        assignment.pop()

    return False


def bt2(csp, assignment, view=None, option=None):
    #======================================================================
    # NC
    #======================================================================
    if option!=None and option['NC']:
        flag = csp.node_consistency_check()
        if flag == False:
            return False
    #======================================================================
    # AC
    #======================================================================
    if option!=None and option['AC']:
        flag = csp.ac3()
        if flag == False:
            return False

    flag = bt2_helper(csp, assignment, view=view, option=option)
    return flag
