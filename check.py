"""Exact consistency checks for squares.md, using Python's standard library."""

from fractions import Fraction as F
from functools import lru_cache


def graph_check():
    """Compare deletion ratios with exhaustive counts on all 3 x 3 subgraphs."""
    activity = F(3, 2)
    vertices = range(9)
    orders = []
    for i in vertices:
        x, y = divmod(i, 3)
        neighbors = [j for j in vertices if abs(x - j // 3) + abs(y - j % 3) == 1]
        orders.append(sorted(neighbors, key=lambda j: (5 * j + i) % 9))

    def independent(s):
        return all(not (s >> j & 1) for i in vertices if s >> i & 1 for j in orders[i])

    terms = [(s, activity ** bin(s).count("1")) for s in range(512) if independent(s)]

    @lru_cache(None)
    def ratio(g, x):
        remaining = g ^ (1 << x)
        result = activity
        for y in reversed(orders[x]):
            if remaining >> y & 1:
                result /= 1 + ratio(remaining, y)
                remaining ^= 1 << y
        return result

    count = 0
    for g in range(512):
        support = [(s, w) for s, w in terms if s & g == s]
        for x in vertices:
            if g >> x & 1:
                p = sum(w for s, w in support if s >> x & 1)
                q = sum(w for s, w in support if not (s >> x & 1))
                if ratio(g, x) != p / q:
                    raise AssertionError((g, x))
                count += 1
    print(f"Deletion ratios: {count} rooted subgraphs passed")


def word_check(d):
    """Enumerate nonbacktracking words, including those with repeated sites."""
    degree = 2 * d
    letters = [i for i in range(-d, d + 1) if i]
    totals = [[F(0), F(0)] for _ in range(7)]

    def extend(word, weight):
        n = len(word)
        if n >= 2:
            totals[n][int(word[-1] != word[-2])] += weight
        if n == 6:
            return
        for step in letters:
            if word and step == -word[-1]:
                continue
            triple = n >= 2 and word[-2] == -step and abs(word[-1]) != abs(step)
            extend(word + (step,), weight / 2 if triple else weight)

    extend((), F(1))
    straight, turn = degree, degree * (degree - 2)
    for n in range(2, 7):
        if totals[n] != [straight, turn]:
            raise AssertionError((d, n))
        straight, turn = straight + turn, (degree - 2) * straight + (degree - F(5, 2)) * turn
    print(f"d={d}: weights for lengths 2 to 6 passed, final sum {sum(totals[6])}")


if __name__ == "__main__":
    graph_check()
    word_check(2)
    word_check(3)
