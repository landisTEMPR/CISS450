_code = {}                                      # constraint string -> compiled code

def evaluate(c, assignment):
    """
    Example:
    evaluate("A != B", [('A', 1), ('B', 2)]) -> True

    The variables are put in their own namespace dictionary. (exec() inside a
    function cannot create local variables for eval() in Python 3.13+.)
    """
    code = _code.get(c)
    if code == None:
        code = _code[c] = compile(c, '<constraint>', 'eval')
    return eval(code, {}, dict(assignment))


def evaluate2(c, assignment):
    """
    Example:
    evaluate2("A != B", [('A', 1), ('B', 2)]) -> True
    evaluate2("A != B", [('A', 1)]) -> True
    evaluate2("A != B", [('A', 1), ('C', 1)]) -> True
    """
    try:
        return evaluate(c, assignment)
    except NameError:
        return True


def is_consistent(csp, assignment):
    """
    Returns true if assignment is consistent, i.e., does not
    violate any constraint in the csp.
    """
    for c in csp.constraint.values():
        if evaluate2(c, assignment) == False:
            return False
    return True


if __name__ == '__main__':
    print(evaluate("x == 1", [('x', 1)]))
    print(evaluate("x == 1", [('x', 1), ('y', 2)]))
    print(evaluate("x == 1", [('x', 2)]))

    try:
        print(evaluate("x == 1", [('y', 1)]))
    except NameError as e:
        pass

    print(evaluate("x == '1'", [('x', '1')]))
    print(evaluate("x == '1'", [('x', '2')]))
    print(evaluate2("A != B", [('A', 1)]))
