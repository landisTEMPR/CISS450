# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================


def matrix(n, s, separator=','):
    """Split s on separator and arrange the values in rows of n
    (the last row may be shorter)."""
    values = s.split(separator)
    return [values[i:i + n] for i in range(0, len(values), n)]


if __name__ == '__main__':
    n = int(input())                        # for instance enter 3
    s = input()                             # for instance enter "a,b,c,d,e,f,g,h,i"

    separator = input()                     # for instance enter ","
                                            # or enter "" for default case
    if separator == '':
        print(matrix(n=n, s=s))
    else:
        print(matrix(n=n, s=s, separator=separator))
