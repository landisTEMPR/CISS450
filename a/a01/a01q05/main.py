# ===========================
# File : main.py
# Author : Brysen Landis
# ===========================
import string

import requests

ALNUM = set(string.digits + string.ascii_letters)


def analyze(text):
    """Frequency dictionary of the characters 0-9, a-z, A-Z in text."""
    freq = {}
    for ch in text:
        if ch in ALNUM:
            freq[ch] = freq.get(ch, 0) + 1
    return freq


def report(freq):
    total = sum(freq.values())
    by_char = sorted(freq.items())                                    # ASCII order
    for ch, n in by_char:
        print(ch, n, n / total)
    print()
    for ch, n in sorted(by_char, key=lambda kv: kv[1], reverse=True):   # stable: ties stay in ASCII order
        print(ch, n, n / total)


def chars(url):
    report(analyze(requests.get(url).text))


if __name__ == '__main__':
    url = input()       # for instance enter "http://www.gutenberg.org/files/1661/1661-h/1661-h.htm"
    chars(url)
