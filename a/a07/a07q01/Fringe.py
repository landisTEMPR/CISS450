"""
Fringe is the base class if fringe subclasses.
    - put, get
    - membership (i.e., __contains__)
    - find and update (later for search such as UCS and heuristic)
    - size
    - __len__ (similar to size)
    - __iter__ (for iteration in a for-loop. This is already done for you.)

A complete Stack and Queue class is provided. However membership check (i.e.
__contains__) is very slow. Therefore we have the following classes:

FSStack and FSQueue

A FSStack object contains a stack and a set. They contain the same values.
The set is used for find membership fast (with O(1) runtime). This is also
the same for FSQueue.
"""

import collections


class Fringe(object):
    def __init__(self):
        object.__init__(self)
    def put(self, x):
        raise NotImplementedError
    def get(self, x):
        raise NotImplementedError
    def __contains__(self):
        raise NotImplementedError
    def size(self):
        raise NotImplementedError
    def __len__(self):
        return 0 # Must be overwritten
    def __contains__(self, x):
        raise NotImplementedError
    def __iter__(self):
        raise NotImplementedError
 
    
class Stack(Fringe):
    def __init__(self):
        Fringe.__init__(self)
        self.deque = collections.deque()
    def put(self, node):
        if node.state not in [n.state for n in self.deque]:
            self.deque.append(node)
    def get(self):
        return self.deque.pop()
    def __len__(self):
        return len(self.deque)
    def size(self):
        return len(self.deque)
    def __contains__(self, node):
        for n in self.deque:
            if node.state == n.state:
                return True
        return False
    def __str__(self):
        s = str(self.deque)[7:-2]
        return '<Stack [%s]>' % s
    def __iter__(self):
        return iter(self.deque)

    
class Queue(Fringe):
    def __init__(self):
        Fringe.__init__(self)
        self.deque = collections.deque()
    def put(self, x):
        self.deque.append(x)
    def get(self):
        return self.deque.popleft()
    def __len__(self):
        return len(self.deque)
    def size(self):
        return len(self.deque)
    def __contains__(self, node):
        for n in self.deque:
            if node.state == n.state:
                return True
        return False
    def __str__(self):
        s = str(self.deque)[7:-2]
        return '<Queue [%s]>' % s
    def __iter__(self):
        return iter(self.deque)


class FSStack(Fringe):
    def __init__(self):
        Fringe.__init__(self)
        self.stack = Stack()
        self.set = set()                        # states in the stack
    def put(self, node):
        if node.state in self.set: return False # unique fringe (same as Stack)
        self.stack.deque.append(node)
        self.set.add(node.state)
        return True
    def get(self):
        node = self.stack.get()
        self.set.remove(node.state)
        return node
    def __len__(self):
        return len(self.stack)
    def size(self):
        return len(self.stack)
    def __contains__(self, node):
        return node.state in self.set
    def __str__(self):
        s = str(self.stack.deque)[7:-2]
        return '<FSStack [%s]>' % s
    def __iter__(self):
        return iter(self.stack)


class FSQueue(Fringe):
    def __init__(self):
        Fringe.__init__(self)
        self.queue = Queue()
        self.set = set()                        # states in the queue
    def put(self, node):
        if node.state in self.set: return False # unique fringe
        self.queue.put(node)
        self.set.add(node.state)
        return True
    def get(self):
        node = self.queue.get()
        self.set.remove(node.state)
        return node
    def __len__(self):
        return len(self.queue)
    def size(self):
        return len(self.queue)
    def __contains__(self, node):
        return node.state in self.set
    def __str__(self):
        s = str(self.queue.deque)[7:-2]
        return '<FSQueue [%s]>' % s
    def __iter__(self):
        return iter(self.queue)


class UCSFringe(Fringe):
    """
    This implements a unique fringe as a priority queue. If a search node n is
    inserted into this fringe (using the put method), node.priority() is
    executed for the priority of the node (which should return the path_cost
    of the node. If node.state does not appear in the fringe, the node
    joins the fringe. If another node n1 has the same state as n, then
    1. If n.priority() >= n1.priority(), n is rejected.
    2. If n.priority() < n1.priority(), then n1 is overwritten by n and
       is then heapify-up.
    """
    def __init__(self):
        Fringe.__init__(self)
        self.array = [] # binary minheap
        self.d = {}     # dictionary of (state, index)
    def put(self, node):
        if node.state in self.d:
            i = self.d[node.state]
            if node.priority() >= self.array[i].priority(): return False
            self.array[i] = node                # overwrite n1 with n
        else:
            self.array.append(node)
            i = len(self.array) - 1
            self.d[node.state] = i
        self.heapify_up(i)
        return True
    def get(self):
        a = self.array
        node = a[0]
        del self.d[node.state]
        last = a.pop()
        if len(a) != 0:
            a[0] = last
            self.d[last.state] = 0
            self.heapify_down(0)
        return node
    def swap(self, i, j):
        a = self.array
        a[i], a[j] = a[j], a[i]
        self.d[a[i].state] = i
        self.d[a[j].state] = j
    def heapify_up(self, i):
        a = self.array
        while i > 0:
            p = (i - 1) // 2
            if a[i].priority() < a[p].priority():
                self.swap(i, p)
                i = p
            else: break
    def heapify_down(self, i):
        a = self.array
        n = len(a)
        while 1:
            l, r = 2 * i + 1, 2 * i + 2
            m = i
            if l < n and a[l].priority() < a[m].priority(): m = l
            if r < n and a[r].priority() < a[m].priority(): m = r
            if m == i: break
            self.swap(i, m)
            i = m
    def check(self):
        """ Raise an exception if the heap or the dictionary is broken """
        a = self.array
        for i in range(1, len(a)):
            if a[(i - 1) // 2].priority() > a[i].priority():
                raise Exception("heap property fails at index %s" % i)
        if len(self.d) != len(a):
            raise Exception("dictionary size %s != heap size %s" % (len(self.d), len(a)))
        for i, node in enumerate(a):
            if self.d[node.state] != i:
                raise Exception("dictionary index wrong for %s" % node.state)
    def __len__(self):
        return len(self.array)
    def size(self):
        return len(self.array)
    def __contains__(self, node):
        return node.state in self.d
    def __str__(self):
        return '<UCSFringe [%s]>' % ', '.join([str(n) for n in self.array])
    def __iter__(self):
        return iter(self.array)


class DLSStack(Fringe):
    """
    Stack for iterative deepening. Not unique: a state can be pushed again if
    it is reached by a shorter path (the depth closed list decides).
    """
    def __init__(self):
        Fringe.__init__(self)
        self.deque = collections.deque()
    def put(self, node):
        self.deque.append(node)
        return True
    def get(self):
        return self.deque.pop()
    def __len__(self):
        return len(self.deque)
    def size(self):
        return len(self.deque)
    def __contains__(self, node):
        for n in self.deque:
            if node.state == n.state: return True
        return False
    def __str__(self):
        s = str(self.deque)[7:-2]
        return '<DLSStack [%s]>' % s
    def __iter__(self):
        return iter(self.deque)
    def clear(self):
        self.deque.clear()


class BTSFringe(Fringe):
    """
    Fringe for backtracking search (bts) without recursion.

    The stack holds search nodes, each with node.actions_left = the actions
    still to be expanded from that node. Only ONE successor of a node is
    generated at a time, so siblings are never in the fringe together.

    get():
      - top node with actions_left == None (the initial node): it has not been
        returned yet, so set its actions_left and return it.
      - top node with no actions left: pop it (backtrack) and look again.
      - otherwise take the first action left, build that successor, push it
        (with its own actions) and return it.
    Successors whose state skip(state) says to ignore (e.g., in the closed
    list or already on the stack) are not generated.
    """
    def __init__(self, problem, Node, skip=None):
        Fringe.__init__(self)
        self.problem = problem
        self.Node = Node
        self.skip = skip if skip != None else (lambda state: False)
        self.stack = []
        self.states = set()                     # states on the stack (fast search)

    def put(self, node):                        # only used for the initial node
        node.actions_left = None
        self.stack.append(node)
        self.states.add(node.state)
        return True

    def get(self):
        while self.stack:
            top = self.stack[-1]
            if top.actions_left == None:        # the initial node
                top.actions_left = list(self.problem.actions(top.state))
                return top
            if len(top.actions_left) == 0:      # nothing left: backtrack
                self.stack.pop()
                self.states.discard(top.state)
                continue
            action = top.actions_left.pop(0)
            state = self.problem.result(top.state, action)
            if state in self.states or self.skip(state):
                continue
            cost = top.path_cost + self.problem.cost(top.state, action)
            child = self.Node(state, top, action, cost,
                              actions_left=list(self.problem.actions(state)))
            self.stack.append(child)
            self.states.add(state)
            return child
        return None

    def __len__(self):
        return len(self.stack)

    def size(self):
        return len(self.stack)

    def __contains__(self, node):
        return node.state in self.states

    def __str__(self):
        return '<BTSFringe [%s]>' % ', '.join(
            '(%s, %s)' % (n.state, n.actions_left) for n in reversed(self.stack))

    def __iter__(self):
        return iter(self.stack)

    def clear(self):
        self.stack = []
        self.states.clear()


if __name__ == '__main__':
    from SearchNode import SearchNode
    print("Testing stackfringe with search nodes from (0,0) -> (1,0) -> (1,1) by actions ['E', 'S']")
    fringe = Stack()
    state00 = (0, 0)
    node00 = SearchNode(state00)
    state01 = (0, 1)
    node01 = SearchNode(state01, node00, 'E', 1)
    state11 = (1, 1)
    node11 = SearchNode(state11, node01, 'S', 1)
    print(node00)
    print(node01)
    print(node11)

    print(fringe)
    fringe.put(node00)
    print(node00 in fringe)
    print(node01 in fringe)
    print(node11 in fringe)
    
    print(fringe)
    fringe.put(node01)
    print(node00 in fringe)
    print(node01 in fringe)
    print(node11 in fringe)

    print(fringe)
    fringe.put(node11)
    print(node00 in fringe)
    print(node01 in fringe)
    print(node11 in fringe)

    print(fringe)
    n = fringe.get()
    print(n)
    print(node00 in fringe)
    print(node01 in fringe)
    print(node11 in fringe)

    print(fringe)
    n = fringe.get()
    print(n)
    print(node00 in fringe)
    print(node01 in fringe)
    print(node11 in fringe)
    
    print(fringe)
    n = fringe.get()
    print(n)
    print(node00 in fringe)
    print(node01 in fringe)
    print(node11 in fringe)

    print(fringe)
    try:    
        n = fringe.get()
        print(n)
    except IndexError:
        print("stack fringe is empty ... cannot get()")
    print(node00 in fringe)
    print(node01 in fringe)
    print(node11 in fringe)

    class TestSearchNode:
        def __init__(self, state, pri):
            self.state = state
            self.pri = pri
        def priority(self):
            return self.pri
        def __str__(self):
            return '<%s %s>' % (self.state, self.pri)

    n0 = TestSearchNode('a', 8)
    n1 = TestSearchNode('b', 7)
    n2 = TestSearchNode('c', 4)
    n3 = TestSearchNode('d', 2)
    n4 = TestSearchNode('e', 6)
    n5 = TestSearchNode('f', 1)

    ns = [n0, n1, n2, n3, n4, n5]
    f = UCSFringe()
    print(f)
    for n in ns:
        f.put(n)
        print("insert", n, "...", f)

    print("Checking fringe ...")
    f.check()

    print("Testing inserting duplicate state with larger priority")
    f.put(TestSearchNode('e',10))
    print(f)

    print("Testing inserting duplicate state with smaller priority")
    f.put(TestSearchNode('e', 0))
    print(f)

    while len(f) != 0:
        n = f.get()
        print("get", n, "...", f)

