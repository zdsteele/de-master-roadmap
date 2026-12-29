"""20 Extra Heaps and Graphs  (7 problems)
From a public 150-question interview list: the ones the earlier files did not have.
"""
from typing import List
from harness import run, T


class MedianFinder:
    """Find Median from Data Stream — LC 295 · Hard
    Task. add_num(x) receives a number; find_median() returns the median of everything so far (the
        mean of the two middle values when the count is even). Target O(log n) per add.
    Input. No setup values. The test calls `add_num(x)` and `find_median()` one after another.
    Output. `find_median` returns a number (it may end in .5); `add_num` returns nothing.
    Example. add 1, add 2, median → 1.5, add 3, median → 2
    """

    def __init__(self) -> None:
        raise NotImplementedError

    def add_num(self, x: int) -> None:
        raise NotImplementedError

    def find_median(self) -> float:
        raise NotImplementedError


def frequency_sort(s: str) -> str:
    """Sort Characters By Frequency — LC 451 · Medium
    Task. Group identical characters together, most frequent first. Ties: smaller character first.
    Input. `s`, a string.
    Output. A string with the same characters, regrouped.
    Example. 'tree' → 'eert'
    """
    raise NotImplementedError


def is_bipartite(graph: List[List[int]]) -> bool:
    """Is Graph Bipartite? — LC 785 · Medium
    Task. graph[u] lists the neighbours of u. Can the nodes be split into two groups so every edge
        crosses between them?
    Input. `graph`, a list where `graph[u]` is the list of nodes joined to node `u` (nodes are
        numbered from 0).
    Output. `True` or `False`.
    Example. [[1,3],[0,2],[1,3],[0,2]] → True
    """
    raise NotImplementedError


def snakes_and_ladders(board: List[List[int]]) -> int:
    """Snakes and Ladders — LC 909 · Medium
    Task. Squares are numbered 1..n*n from the bottom-left, alternating direction each row. Each
        move goes forward 1-6; a square holding a number (not -1) sends you there (once per move).
        Return the fewest moves to reach n*n, or -1.
    Input. `board`, an n x n list of rows; `-1` means an ordinary square, any other number is where
        that square sends you.
    Output. The fewest moves as an integer, or `-1`.
    Example. [[-1,-1],[-1,3]] → 1
    """
    raise NotImplementedError


def bellman_ford(n: int, edges: List[List[int]], src: int) -> List[int]:
    """Bellman-Ford Shortest Paths · Medium
    Task. edges are [u, v, weight], directed, weights may be negative. Return the shortest distance
        from src to every node (100000000 if unreachable), or [-1] if a negative cycle is reachable.
    Input. `n`, the number of nodes (numbered from 0); `edges`, a list of `[u, v, weight]` going
        from u to v; `src`, the start node.
    Output. A list of n distances, or `[-1]`.
    Example. 3 nodes, [[0,1,5],[1,2,-2]], src 0 → [0,5,3]
    """
    raise NotImplementedError


def has_cycle_undirected(n: int, edges: List[List[int]]) -> bool:
    """Detect a Cycle in an Undirected Graph · Medium
    Task. n nodes and undirected edges [u, v] with no duplicates or self-loops. Is there a cycle?
        Try Union-Find.
    Input. `n`, the number of nodes (numbered from 0); `edges`, a list of `[u, v]` pairs, usable
        both ways.
    Output. `True` or `False`.
    Example. 3, [[0,1],[1,2],[2,0]] → True
    """
    raise NotImplementedError


def minimum_spanning_tree(n: int, edges: List[List[int]]) -> int:
    """Minimum Spanning Tree (Prim / Kruskal) · Medium
    Task. edges are [u, v, weight], undirected. Return the total weight of the cheapest set of edges
        connecting all n nodes, or -1 if impossible.
    Input. `n`, the number of nodes (numbered from 0); `edges`, a list of `[u, v, weight]`, usable
        both ways.
    Output. The total weight as an integer, or `-1`.
    Example. 3, [[0,1,5],[1,2,3],[0,2,1]] → 4
    """
    raise NotImplementedError


# ---------------------------------------------------------------- tests (the expected answers are written out, so nothing here solves a problem)
def _ops(cls):
    def play(ops):
        obj = cls()
        return [getattr(obj, op[0])(*op[1:]) for op in ops]
    return play


if __name__ == "__main__":
    run(
        T("median_finder", _ops(MedianFinder), [
            (([('add_num', 1), ('add_num', 2), ('find_median',), ('add_num', 3), ('find_median',)],), [None, None, 1.5, None, 2.0]),
            (([('add_num', 1), ('add_num', -8), ('add_num', 8), ('add_num', 9)],), [None, None, None, None]),
            (([('add_num', -8), ('add_num', -7), ('add_num', -7), ('add_num', 8), ('add_num', 9), ('add_num', -2), ('find_median',), ('add_num', -8), ('add_num', 3), ('add_num', -2)],), [None, None, None, None, None, None, -4.5, None, None, None]),
            (([('add_num', -8), ('find_median',), ('add_num', -5), ('add_num', 9), ('add_num', -4), ('add_num', 9), ('find_median',), ('add_num', 8), ('find_median',), ('add_num', -3)],), [None, -8.0, None, None, None, None, -4.0, None, 2.0, None]),
            (([('add_num', 6), ('add_num', 1), ('add_num', 5), ('add_num', -2), ('find_median',), ('find_median',), ('add_num', 9), ('add_num', 6), ('find_median',), ('find_median',)],), [None, None, None, None, 3.0, 3.0, None, None, 5.5, 5.5]),
            (([('add_num', 0), ('find_median',), ('add_num', 4), ('add_num', 1), ('add_num', 6), ('add_num', -7), ('find_median',), ('add_num', 1), ('add_num', 2), ('add_num', 9), ('find_median',)],), [None, 0.0, None, None, None, None, 1.0, None, None, None, 1.5]),
            (([('add_num', -7), ('find_median',), ('add_num', -7)],), [None, -7.0, None]),
            (([('add_num', -8), ('find_median',), ('find_median',), ('find_median',), ('add_num', 3), ('find_median',)],), [None, -8.0, -8.0, -8.0, None, -2.5]),
            (([('add_num', 2), ('find_median',)],), [None, 2.0]),
            (([('add_num', 2), ('find_median',), ('add_num', -3), ('find_median',)],), [None, 2.0, None, -0.5]),
            (([('add_num', -5), ('add_num', 6), ('add_num', 5), ('add_num', -1), ('find_median',)],), [None, None, None, None, 2.0]),
            (([('add_num', 4), ('add_num', 4), ('find_median',), ('find_median',), ('add_num', -2), ('add_num', -4), ('add_num', -2), ('add_num', 9), ('add_num', 0), ('add_num', 4)],), [None, None, 4.0, 4.0, None, None, None, None, None, None]),
            (([('add_num', 8), ('find_median',), ('add_num', -5), ('find_median',), ('add_num', -8), ('add_num', 8), ('add_num', 3)],), [None, 8.0, None, 1.5, None, None, None]),
            (([('add_num', 3), ('add_num', 3), ('add_num', -7)],), [None, None, None]),
            (([('add_num', -3), ('add_num', 1), ('find_median',), ('add_num', 9), ('add_num', -6), ('find_median',), ('find_median',), ('add_num', -3), ('find_median',)],), [None, None, -1.0, None, None, -1.0, -1.0, None, -3.0]),
            (([('add_num', -5), ('find_median',), ('find_median',), ('add_num', -6), ('find_median',), ('find_median',)],), [None, -5.0, -5.0, None, -5.5, -5.5]),
            (([('add_num', 5), ('add_num', -7), ('add_num', 1), ('find_median',), ('add_num', -4), ('add_num', -3), ('find_median',), ('add_num', -5), ('find_median',)],), [None, None, None, 1.0, None, None, -3.0, None, -3.5]),
            (([('add_num', -9), ('add_num', -7), ('find_median',), ('add_num', 2), ('find_median',), ('add_num', -2), ('add_num', 7), ('add_num', -2), ('find_median',), ('find_median',)],), [None, None, -8.0, None, -7.0, None, None, None, -2.0, -2.0]),
            (([('add_num', -3), ('find_median',), ('find_median',), ('add_num', 7), ('add_num', -9)],), [None, -3.0, -3.0, None, None]),
            (([('add_num', -9), ('add_num', -3), ('find_median',), ('find_median',), ('add_num', 2), ('find_median',)],), [None, None, -6.0, -6.0, None, -3.0]),
            (([('add_num', 2), ('add_num', -2), ('add_num', 1)],), [None, None, None]),
            (([('add_num', -3), ('find_median',), ('find_median',), ('find_median',), ('add_num', 2), ('find_median',), ('add_num', -6), ('find_median',), ('find_median',)],), [None, -3.0, -3.0, -3.0, None, -0.5, None, -3.0, -3.0]),
            (([('add_num', -3), ('find_median',), ('add_num', 1), ('add_num', 3), ('add_num', -7), ('find_median',), ('add_num', -5), ('add_num', 9), ('find_median',)],), [None, -3.0, None, None, None, -1.0, None, None, -1.0]),
            (([('add_num', -5), ('find_median',), ('find_median',), ('find_median',), ('add_num', 8), ('add_num', -9), ('add_num', -6), ('add_num', -5), ('add_num', -3), ('find_median',), ('add_num', -1)],), [None, -5.0, -5.0, -5.0, None, None, None, None, None, -5.0, None]),
            (([('add_num', -3), ('add_num', 9), ('add_num', 8), ('add_num', -5), ('add_num', 2), ('find_median',)],), [None, None, None, None, None, 2.0]),
            (([('add_num', 9), ('add_num', 7), ('add_num', -5), ('add_num', -9), ('find_median',), ('find_median',), ('find_median',), ('find_median',), ('add_num', -5), ('add_num', -6)],), [None, None, None, None, 1.0, 1.0, 1.0, 1.0, None, None]),
            (([('add_num', 8), ('add_num', 7)],), [None, None]),
            (([('add_num', 7), ('add_num', -6), ('find_median',), ('add_num', -3), ('add_num', -6), ('add_num', 8), ('add_num', -7), ('add_num', 7), ('find_median',), ('add_num', -1)],), [None, None, 0.5, None, None, None, None, None, -3.0, None]),
            (([('add_num', 5), ('add_num', 6), ('add_num', -2), ('find_median',), ('find_median',), ('find_median',), ('add_num', 8), ('find_median',), ('add_num', 5), ('add_num', -6)],), [None, None, None, 5.0, 5.0, 5.0, None, 5.5, None, None]),
            (([('add_num', 3), ('add_num', -2), ('add_num', -3), ('find_median',), ('find_median',), ('find_median',), ('add_num', 2), ('add_num', -5), ('find_median',)],), [None, None, None, -2.0, -2.0, -2.0, None, None, -2.0]),
            (([('add_num', -2), ('add_num', 6), ('add_num', -2)],), [None, None, None])]),
        T("frequency_sort", frequency_sort, [
            (('tree',), 'eert'),
            (('cccaaa',), 'aaaccc'),
            (('Aabb',), 'bbAa'),
            (('bAaaac',), 'aaaAbc'),
            (('abaaAAabaA',), 'aaaaaAAAbb'),
            (('a',), 'a'),
            (('aAab',), 'aaAb'),
            (('b',), 'b'),
            (('Abacb',), 'bbAac'),
            (('bc',), 'bc'),
            (('aa',), 'aa'),
            (('bAAcAAccbb',), 'AAAAbbbccc'),
            (('acAc',), 'ccAa'),
            (('caaAbcbA',), 'AAaabbcc'),
            (('aacccAA',), 'cccAAaa'),
            (('ac',), 'ac'),
            (('aacAcAca',), 'aaacccAA'),
            (('cbaAabcb',), 'bbbaaccA'),
            (('AAAa',), 'AAAa'),
            (('AAc',), 'AAc'),
            (('AcA',), 'AAc'),
            (('Abbabb',), 'bbbbAa'),
            (('baAb',), 'bbAa'),
            (('cabAc',), 'ccAab'),
            (('cbaAAAAAaA',), 'AAAAAAaabc'),
            (('ababAba',), 'aaabbbA'),
            (('aaabac',), 'aaaabc'),
            (('aabAbcccAa',), 'aaacccAAbb'),
            (('AA',), 'AA'),
            (('AcabaccA',), 'cccAAaab'),
            (('abc',), 'abc'),
            (('aca',), 'aac'),
            (('cbcbc',), 'cccbb')]),
        T("is_bipartite", is_bipartite, [
            (([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]],), False),
            (([[1, 3], [0, 2], [1, 3], [0, 2]],), True),
            (([[]],), True),
            (([[], [], []],), True),
            (([[]],), True),
            (([[2], [], [0]],), True),
            (([[]],), True),
            (([[], [], [], []],), True),
            (([[3], [3], [3], [4, 0, 1, 2], [3]],), True),
            (([[1], [0]],), True),
            (([[3, 1], [2, 0], [1, 3], [2, 0]],), True),
            (([[1, 5], [4, 3, 0, 5], [5], [1], [1, 5], [2, 4, 1, 0]],), False),
            (([[4, 1, 5, 2, 3], [0], [0], [5, 0], [0, 5], [3, 0, 4]],), False),
            (([[1, 2], [0], [0]],), True),
            (([[1, 4], [3, 0, 2], [1, 3], [1, 2], [0]],), False),
            (([[]],), True),
            (([[1, 2], [0, 2], [0, 1]],), False),
            (([[1], [3, 4, 2, 0], [1], [1, 4], [3, 1]],), False),
            (([[2, 4], [], [4, 0], [4], [3, 2, 0]],), False),
            (([[]],), True),
            (([[]],), True),
            (([[2, 1], [2, 0], [0, 1]],), False),
            (([[3, 2], [3], [3, 0], [1, 0, 2]],), False),
            (([[2], [2], [1, 0]],), True),
            (([[5, 1], [4, 0], [], [4], [1, 3], [0]],), True),
            (([[2, 1], [2, 0], [0, 1]],), False),
            (([[4, 2], [], [3, 0], [2], [0]],), True),
            (([[], [], [], []],), True),
            (([[], []],), True),
            (([[1], [0]],), True),
            (([[], []],), True),
            (([[], [], []],), True),
            (([[]],), True)]),
        T("snakes_and_ladders", snakes_and_ladders, [
            (([[-1, -1], [-1, 3]],), 1),
            (([[-1, -1], [-1, -1]],), 1),
            (([[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]],), 2),
            (([[-1, -1, -1, -1], [-1, -1, -1, -1], [2, -1, -1, -1], [-1, -1, 4, -1]],), 3),
            (([[-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, -1, -1]],), 3),
            (([[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]],), 2),
            (([[-1, 1], [-1, -1]],), 1),
            (([[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]],), 2),
            (([[-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]],), 4),
            (([[-1, -1], [-1, -1]],), 1),
            (([[-1, 1], [-1, 1]],), 1),
            (([[-1, -1, -1], [2, 3, -1], [-1, -1, -1]],), 2),
            (([[-1, 6, 11, -1], [14, 3, 7, -1], [-1, 4, -1, -1], [-1, -1, 7, -1]],), 3),
            (([[3, -1, -1, -1, -1], [10, -1, 16, -1, 10], [8, 24, -1, -1, -1], [-1, 3, -1, 23, -1], [-1, -1, -1, -1, -1]],), 2),
            (([[-1, 2], [-1, -1]],), 1),
            (([[16, -1, -1, 12, -1], [-1, 19, -1, -1, -1], [-1, 11, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, 22, 25, -1]],), 1),
            (([[-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, 9, -1]],), 4),
            (([[-1, 19, 15, 10, -1], [-1, -1, -1, -1, 12], [23, -1, 1, 22, -1], [-1, -1, -1, 20, -1], [-1, -1, 24, -1, 16]],), 2),
            (([[-1, -1], [-1, -1]],), 1),
            (([[-1, -1, -1, 8], [-1, -1, -1, -1], [13, -1, -1, -1], [-1, -1, -1, -1]],), 3),
            (([[-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, 15, -1], [-1, -1, -1, -1, -1]],), 3),
            (([[-1, -1, 13, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, 12], [23, 5, -1, -1, 8], [-1, -1, -1, 6, -1]],), 3),
            (([[-1, -1, -1], [-1, -1, -1], [-1, -1, -1]],), 2),
            (([[21, -1, 24, 17, -1], [-1, 12, -1, -1, -1], [1, 5, -1, -1, -1], [-1, -1, -1, 9, 14], [-1, -1, -1, -1, -1]],), 3),
            (([[-1, 4], [-1, -1]],), 1),
            (([[-1, 13, -1, -1, -1], [-1, -1, -1, -1, 6], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, 7, 7, 11]],), 4),
            (([[-1, -1], [-1, -1]],), 1),
            (([[-1, 1], [-1, 1]],), 1),
            (([[-1, -1], [-1, -1]],), 1),
            (([[-1, 9, -1, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, 20, -1, -1], [-1, -1, -1, -1, -1], [-1, -1, -1, -1, -1]],), 3),
            (([[-1, 16, -1, 9], [10, -1, -1, -1], [-1, -1, -1, -1], [-1, -1, 11, -1]],), 2),
            (([[-1, 3, -1, 9, -1], [-1, 1, 12, -1, -1], [-1, -1, -1, -1, -1], [-1, 18, -1, 12, 23], [-1, 7, -1, -1, -1]],), 2),
            (([[-1, 13, 8, -1], [-1, -1, 7, -1], [-1, -1, -1, -1], [-1, -1, -1, -1]],), 3)]),
        T("bellman_ford", bellman_ford, [
            ((3, [[0, 1, 5], [1, 2, -2]], 0), [0, 5, 3]),
            ((2, [[0, 1, 1], [1, 0, -2]], 0), [-1]),
            ((3, [[0, 1, 4]], 0), [0, 4, 100000000]),
            ((3, [[2, 1, 6], [1, 0, -3]], 2), [3, 6, 0]),
            ((2, [], 1), [100000000, 0]),
            ((4, [[3, 1, 6], [1, 3, 3], [0, 3, -3], [3, 0, 0]], 0), [-1]),
            ((5, [[3, 2, 7], [3, 0, 5], [2, 4, 3]], 2), [100000000, 100000000, 0, 100000000, 3]),
            ((4, [[3, 1, 4], [2, 3, 2], [0, 3, 8], [0, 1, 4]], 2), [100000000, 6, 0, 2]),
            ((5, [], 0), [0, 100000000, 100000000, 100000000, 100000000]),
            ((3, [[2, 1, 7], [0, 2, 4], [1, 0, 1], [2, 0, 8]], 1), [1, 0, 5]),
            ((3, [[0, 2, -3], [2, 0, 0], [2, 1, 1]], 0), [-1]),
            ((2, [[0, 1, 4]], 0), [0, 4]),
            ((2, [[0, 1, 5]], 1), [100000000, 0]),
            ((2, [[0, 1, 1], [1, 0, 8]], 1), [8, 0]),
            ((3, [[2, 0, -1]], 0), [0, 100000000, 100000000]),
            ((2, [[1, 0, 6]], 0), [0, 100000000]),
            ((3, [[2, 0, 6], [2, 1, 2], [1, 2, -1], [0, 2, 8]], 2), [6, 2, 0]),
            ((5, [[0, 3, -3], [1, 0, -2], [2, 1, -3], [1, 2, 6]], 1), [-2, 0, 6, -5, 100000000]),
            ((5, [[2, 0, -2], [3, 0, -1]], 0), [0, 100000000, 100000000, 100000000, 100000000]),
            ((3, [[0, 2, -3], [0, 1, 0], [2, 0, 5], [1, 2, 2]], 0), [0, 0, -3]),
            ((5, [[3, 0, 0], [2, 3, 0], [4, 3, 5], [1, 3, 4], [1, 0, 2]], 0), [0, 100000000, 100000000, 100000000, 100000000]),
            ((1, [], 0), [0]),
            ((3, [[0, 1, -2], [1, 2, 0]], 0), [0, -2, -2]),
            ((2, [], 1), [100000000, 0]),
            ((2, [[0, 1, 6], [1, 0, -3]], 1), [-3, 0]),
            ((3, [[1, 0, -1], [1, 2, 3], [0, 2, 7]], 1), [-1, 0, 3]),
            ((1, [], 0), [0]),
            ((4, [[1, 3, 6], [2, 0, 4], [2, 1, 7], [1, 0, 2]], 1), [2, 0, 100000000, 6]),
            ((5, [[3, 2, 5], [2, 1, 3]], 1), [100000000, 0, 100000000, 100000000, 100000000]),
            ((1, [], 0), [0]),
            ((5, [[1, 2, 7], [3, 4, 5]], 4), [100000000, 100000000, 100000000, 100000000, 0]),
            ((5, [[2, 4, 1], [1, 2, 4], [3, 1, 5], [0, 3, 5], [3, 2, 4]], 4), [100000000, 100000000, 100000000, 100000000, 0]),
            ((2, [[0, 1, 0], [1, 0, 4]], 0), [0, 0])]),
        T("has_cycle_undirected", has_cycle_undirected, [
            ((3, [[0, 1], [1, 2], [2, 0]]), True),
            ((4, [[0, 1], [2, 3]]), False),
            ((1, []), False),
            ((3, []), False),
            ((1, []), False),
            ((3, [[0, 2]]), False),
            ((1, []), False),
            ((4, []), False),
            ((5, [[3, 4], [0, 3], [1, 3], [2, 3]]), False),
            ((2, [[0, 1]]), False),
            ((4, [[1, 2], [2, 3], [0, 3], [0, 1]]), True),
            ((6, [[1, 4], [2, 5], [4, 5], [1, 3], [0, 1], [1, 5], [0, 5]]), True),
            ((6, [[3, 5], [0, 4], [0, 1], [0, 5], [4, 5], [0, 2], [0, 3]]), True),
            ((3, [[0, 1], [0, 2]]), False),
            ((5, [[1, 3], [0, 1], [1, 2], [0, 4], [2, 3]]), True),
            ((1, []), False),
            ((3, [[0, 1], [0, 2], [1, 2]]), True),
            ((5, [[1, 3], [3, 4], [1, 4], [1, 2], [0, 1]]), True),
            ((5, [[3, 4], [2, 4], [0, 2], [0, 4]]), True),
            ((1, []), False),
            ((1, []), False),
            ((3, [[0, 2], [1, 2], [0, 1]]), True),
            ((4, [[1, 3], [0, 3], [2, 3], [0, 2]]), True),
            ((3, [[1, 2], [0, 2]]), False),
            ((6, [[1, 4], [3, 4], [0, 5], [0, 1]]), False),
            ((3, [[0, 2], [1, 2], [0, 1]]), True),
            ((5, [[0, 4], [2, 3], [0, 2]]), False),
            ((4, []), False),
            ((2, []), False),
            ((2, [[0, 1]]), False),
            ((2, []), False),
            ((3, []), False),
            ((1, []), False)]),
        T("minimum_spanning_tree", minimum_spanning_tree, [
            ((3, [[0, 1, 5], [1, 2, 3], [0, 2, 1]]), 4),
            ((3, [[0, 1, 5]]), -1),
            ((1, []), 0),
            ((3, [[0, 1, 19], [0, 2, 2], [0, 2, 3], [0, 1, 14], [0, 2, 3]]), 16),
            ((2, [[0, 1, 18], [1, 0, 18], [0, 1, 10], [0, 1, 19], [1, 0, 8]]), 8),
            ((3, [[0, 2, 16], [0, 1, 19], [1, 0, 6], [2, 0, 3], [2, 1, 17], [2, 1, 11], [1, 2, 12]]), 9),
            ((1, []), 0),
            ((4, [[3, 2, 3], [0, 3, 9], [2, 3, 3], [3, 2, 15], [2, 1, 12], [0, 1, 5]]), 17),
            ((6, [[0, 1, 12], [3, 5, 3], [3, 5, 18], [3, 4, 13], [0, 2, 16], [1, 3, 5]]), 49),
            ((6, [[0, 3, 5], [4, 5, 6], [0, 1, 13], [1, 4, 1], [3, 4, 12], [2, 0, 5]]), 29),
            ((4, [[0, 3, 7], [0, 2, 16], [0, 1, 13]]), 36),
            ((2, [[0, 1, 4]]), 4),
            ((5, [[0, 2, 7], [0, 1, 12], [0, 3, 15], [2, 3, 4], [0, 1, 4], [0, 3, 9], [3, 4, 10]]), 25),
            ((5, [[2, 3, 3], [0, 1, 5], [2, 4, 17], [4, 2, 8], [0, 2, 17], [1, 2, 8]]), 24),
            ((2, [[0, 1, 1]]), 1),
            ((3, [[0, 1, 7], [2, 1, 12], [0, 1, 20], [0, 2, 4]]), 11),
            ((5, [[0, 2, 16], [3, 2, 3], [0, 4, 13], [1, 3, 6], [1, 3, 3], [3, 4, 13], [0, 1, 6], [1, 0, 5]]), 24),
            ((2, [[0, 1, 1]]), 1),
            ((6, [[0, 3, 1], [0, 1, 14], [2, 4, 17], [4, 5, 11], [4, 3, 5], [0, 2, 15]]), 46),
            ((5, [[0, 2, 5], [0, 1, 15], [1, 2, 2], [4, 3, 4], [0, 3, 18], [1, 3, 20], [0, 4, 15], [0, 4, 11], [4, 0, 8]]), 19),
            ((6, [[0, 4, 8], [1, 5, 10], [0, 1, 18], [0, 3, 13], [0, 2, 15]]), 64),
            ((2, [[0, 1, 16]]), 16),
            ((2, [[0, 1, 17]]), 17),
            ((4, [[2, 3, 3], [1, 2, 1], [0, 1, 12], [0, 3, 4], [0, 3, 9], [0, 1, 11], [0, 1, 9], [1, 3, 15]]), 8),
            ((6, [[0, 3, 1], [2, 4, 3], [2, 4, 14], [0, 1, 2], [0, 2, 14], [1, 5, 3], [1, 3, 1]]), 22),
            ((1, []), 0),
            ((3, [[0, 1, 10], [1, 0, 9], [2, 0, 9], [0, 2, 10], [0, 2, 1]]), 10),
            ((2, []), -1),
            ((6, [[1, 4, 13], [0, 3, 8], [0, 1, 16], [1, 2, 17]]), -1),
            ((6, [[1, 0, 10], [1, 5, 9], [0, 2, 12], [2, 4, 11], [0, 1, 14], [0, 2, 13], [2, 3, 10], [2, 4, 2]]), 43),
            ((4, [[0, 1, 8], [0, 3, 5], [0, 2, 17], [0, 1, 1], [2, 1, 8], [0, 2, 3]]), 9),
            ((2, [[0, 1, 2], [0, 1, 3], [0, 1, 5], [1, 0, 17], [1, 0, 13], [1, 0, 1]]), 1),
            ((1, []), 0)]),
    )
