# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================


def mergesort(xs, verbose=False):

    def merge(xs, start, mid, end, t):
        """Merge the sorted runs xs[start:mid] and xs[mid:end] using t."""
        t.clear()
        i, j = start, mid
        while i < mid and j < end:
            if xs[i] <= xs[j]:
                t.append(xs[i])
                i += 1
            else:
                t.append(xs[j])
                j += 1
        t.extend(xs[i:mid])
        t.extend(xs[j:end])
        xs[start:end] = t

    def mergesort_(xs, start, end, t, verbose=False):
        """Sort xs[start:end] in place."""
        if end - start <= 1:
            return
        mid = (start + end) // 2
        mergesort_(xs, start, mid, t, verbose)
        mergesort_(xs, mid, end, t, verbose)
        merge(xs, start, mid, end, t)
        if verbose:
            print(xs)

    t = []  # temporary array
    n = len(xs)
    mergesort_(xs, 0, n, t, verbose)


if __name__ == '__main__':
    s = input()     # for instance enter "51,32,1,23,47" (w/o quotes)
                    # to sort [51, 32, 1, 23, 47]
    xs = [int(_) for _ in s.split(',') if _ != '']
    mergesort(xs, verbose=True)
    print(xs)
