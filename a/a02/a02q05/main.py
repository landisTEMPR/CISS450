# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================
import time

from UniqueDeque import UniqueDeque, DuplicateError

if __name__ == '__main__':
    dq = UniqueDeque()
    dq.insert_tail(1)
    print(dq)               # [1]
    dq.insert_tail(5)
    print(dq)               # [1, 5]
    dq.insert_head(6)
    print(dq)               # [6, 1, 5]
    x = dq.find(1)
    print(x)                # 1
    x = dq.find(42)
    print(x)                # None
    try:
        dq.insert_tail(1)
    except DuplicateError:
        print("duplicate")  # duplicate
    print(len(dq))          # 3
    x = dq.delete_tail()
    print(x)                # 5
    print(dq)               # [6, 1]
    x = dq.delete_head()
    print(x)                # 6
    print(dq)               # [1]
    dq.clear()
    print(dq)               # []

    # find is O(1): searching a huge deque is as fast as a small one
    dq = UniqueDeque(range(1000000))
    start = time.time()
    for _ in range(100000):
        dq.find(999999)
    print("100000 finds in a deque of 1000000 values: %.3f s" % (time.time() - start))
