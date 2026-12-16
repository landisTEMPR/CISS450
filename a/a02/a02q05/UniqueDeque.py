# ===========================
# File : UniqueDeque.py
# Author : Brysen Landis
# ===========================
from DLList import DLList


class DuplicateError(Exception):
    pass


class UniqueDeque:
    '''
    A doubly linked list of unique values with O(1) find: besides the list,
    a dictionary maps each value to the node that holds it.
    '''
    def __init__(self, values=None):
        self.__list = DLList()
        self.__node = {}
        if values is not None:
            for value in values:
                self.insert_tail(value)

    def __check(self, value):
        if value in self.__node:
            raise DuplicateError("duplicate value %s" % (value,))

    def __len__(self):
        return len(self.__list)

    def __iter__(self):
        return iter(self.__list)

    def __contains__(self, value):
        return value in self.__node

    def __eq__(self, other):
        return isinstance(other, UniqueDeque) and self.get_list() == other.get_list()

    def __str__(self):
        return str(self.__list)

    def __repr__(self):
        return "<UniqueDeque %s>" % repr(self.__list)

    def get_list(self):
        return self.__list.get_list()

    def is_empty(self):
        return self.__list.is_empty()

    def clear(self):
        self.__list.clear()
        self.__node.clear()

    def insert_head(self, value):
        self.__check(value)
        self.__node[value] = self.__list.insert_head(value)

    def insert_tail(self, value):
        self.__check(value)
        self.__node[value] = self.__list.insert_tail(value)

    def delete_head(self):
        value = self.__list.delete_head()
        self.__node.pop(value, None)
        return value

    def delete_tail(self):
        value = self.__list.delete_tail()
        self.__node.pop(value, None)
        return value

    def delete(self, value):
        """Remove value (O(1)); returns the value or None if not present."""
        node = self.__node.pop(value, None)
        if node is None:
            return None
        return self.__list.unlink(node)

    def get_head(self):
        return self.__list.head

    def get_tail(self):
        return self.__list.tail

    head = property(get_head, None)
    tail = property(get_tail, None)

    def find(self, value):
        """Reference to the node containing value, or None. O(1)."""
        return self.__node.get(value)

    def insert_before(self, key, node):
        self.__check(key)
        self.__node[key] = self.__list.insert_before(key, node)

    def insert_after(self, key, node):
        self.__check(key)
        self.__node[key] = self.__list.insert_after(key, node)
