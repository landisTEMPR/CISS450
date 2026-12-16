# ===========================
# File : DLList.py
# Author : Brysen Landis
# ===========================


class DLNode:
    def __init__(self, value=None,
                 next=None, prev=None,
                 is_sentinel=False):
        # To make things simple, I'm using sentinel nodes. Also,
        # I do not use a separate class for sentinel nodes. I simply
        # include a variable __is_sentinel to tell me if the node is
        # a sentinel node.
        self.__value = value
        self.__next = next
        self.__prev = prev
        self.__is_sentinel = is_sentinel

    def get_next(self):
        return self.__next

    def set_next(self, next):
        self.__next = next

    def get_prev(self):
        return self.__prev

    def set_prev(self, prev):
        self.__prev = prev

    def get_value(self):
        return self.__value

    def set_value(self, value):
        self.__value = value

    def get_is_sentinel(self):
        return self.__is_sentinel

    # Use next_ to avoid confusion with the next keyword.
    prev = property(get_prev, set_prev)
    next_ = property(get_next, set_next)
    is_sentinel = property(get_is_sentinel, None)
    value = property(get_value, set_value)

    def __repr__(self):
        return "<DLNode %s value:%s, prev:%s, next:%s>" % (id(self),
                                                          self.__value,
                                                          id(self.__prev),
                                                          id(self.__next))

    def __str__(self):
        return "%s" % self.__value

    def __eq__(self, node):
        # Returns true if self.__value and node.__value are the same
        return isinstance(node, DLNode) and self.__value == node.__value

    __hash__ = object.__hash__


class DLList:
    def __init__(self, values=None):
        head_sentinel = DLNode(is_sentinel=True)
        tail_sentinel = DLNode(is_sentinel=True)
        head_sentinel.set_next(tail_sentinel)
        tail_sentinel.set_prev(head_sentinel)
        self.__tail_sentinel = tail_sentinel
        self.__head_sentinel = head_sentinel
        self.__len = 0
        if values is not None:
            for value in values:
                self.insert_tail(value)

    # ---- helpers ----------------------------------------------------------
    def __nodes(self):
        node = self.__head_sentinel.get_next()
        while not node.get_is_sentinel():
            yield node
            node = node.get_next()

    def __link_between(self, value, prev, next):
        node = DLNode(value, next=next, prev=prev)
        prev.set_next(node)
        next.set_prev(node)
        self.__len += 1
        return node

    def unlink(self, node):
        """Remove node from the list and return its value."""
        prev, next = node.get_prev(), node.get_next()
        prev.set_next(next)
        next.set_prev(prev)
        self.__len -= 1
        return node.get_value()

    def __iter__(self):
        for node in self.__nodes():
            yield node.get_value()

    # ---- required methods -------------------------------------------------
    def __len__(self):
        return self.__len

    def __eq__(self, other):
        return isinstance(other, DLList) and self.get_list() == other.get_list()

    def get_list(self):
        return list(self)

    def __str__(self):
        return str(self.get_list())

    def __repr__(self):
        return "<DLList %s [%s]>" % (id(self), ', '.join(repr(n) for n in self.__nodes()))

    def is_empty(self):
        return self.__len == 0

    def clear(self):
        self.__head_sentinel.set_next(self.__tail_sentinel)
        self.__tail_sentinel.set_prev(self.__head_sentinel)
        self.__len = 0

    def insert_head(self, value):
        return self.__link_between(value, self.__head_sentinel, self.__head_sentinel.get_next())

    def insert_tail(self, value):
        return self.__link_between(value, self.__tail_sentinel.get_prev(), self.__tail_sentinel)

    def delete_head(self):
        if self.is_empty():
            return None
        return self.unlink(self.__head_sentinel.get_next())

    def delete_tail(self):
        if self.is_empty():
            return None
        return self.unlink(self.__tail_sentinel.get_prev())

    def get_head(self):
        return None if self.is_empty() else self.__head_sentinel.get_next().get_value()

    def set_head(self, value):
        if self.is_empty():
            self.insert_head(value)
        else:
            self.__head_sentinel.get_next().set_value(value)

    def get_tail(self):
        return None if self.is_empty() else self.__tail_sentinel.get_prev().get_value()

    def set_tail(self, value):
        if self.is_empty():
            self.insert_tail(value)
        else:
            self.__tail_sentinel.get_prev().set_value(value)

    head = property(get_head, set_head)
    tail = property(get_tail, set_tail)

    def find(self, value):
        for node in self.__nodes():
            if node.get_value() == value:
                return node
        return None

    def insert_before(self, key, node):
        return self.__link_between(key, node.get_prev(), node)

    def insert_after(self, key, node):
        return self.__link_between(key, node, node.get_next())
