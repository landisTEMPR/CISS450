# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================
from DLList import DLList

if __name__ == '__main__':
    xs = DLList([1, 2, 3])
    print(xs)
    print(repr(xs))

    xs = DLList([1, 2, 3])
    ys = xs.get_list()
    print(ys, type(ys))

    xs = DLList(); print(xs.head, xs, xs.tail, len(xs), xs.is_empty())
    xs.insert_head(5); print(xs.head, xs, xs.tail, len(xs), xs.is_empty())
    xs.insert_head(2); print(xs.head, xs, xs.tail, len(xs), xs.is_empty())
    xs.insert_tail(6); print(xs.head, xs, len(xs), xs.is_empty())
    xs.head = 1234; print(xs.head, xs, xs.tail, len(xs), xs.is_empty())
    xs.tail = 5678; print(xs.head, xs, xs.tail, len(xs), xs.is_empty())
    x = xs.delete_head()
    print(x)
    print(xs.head, xs, xs.tail, len(xs), xs.is_empty())
    x = xs.delete_tail()
    print(x)
    print(xs.head, xs, xs.tail, len(xs), xs.is_empty())

    xs = DLList([1, 2, 3])
    xs.clear()
    print(xs.head, xs, xs.tail, len(xs), xs.is_empty())

    xs = DLList([1, 2, 3])
    node = xs.find(2)
    xs.insert_before(10, node)
    xs.insert_after(20, node)
    print(xs, repr(xs.find(42)), xs == DLList([1, 10, 2, 20, 3]))
