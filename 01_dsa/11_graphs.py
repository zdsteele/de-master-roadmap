"""11 Graphs  (10 problems)
Theory: representations (adjacency list dict[int, list[int]] is the default; matrix for dense;
grid = implicit graph with 4/8 neighbours). DFS (recursion/stack) = explore, connected components,
cycle detection. BFS (deque) = shortest path in UNWEIGHTED graphs, multi-source spreading.
Topological sort = Kahn (indegree queue) or DFS post-order. Weighted: Dijkstra (heap, no negative
edges), Prim/Kruskal for MST. Always track `visited` BEFORE enqueue to avoid duplicates.
"""
from typing import List, Optional
from collections import deque, defaultdict  # noqa: F401
import heapq  # noqa: F401
from harness import T, run


def valid_path(n: int, edges: List[List[int]], source: int, destination: int) -> bool:
    """Find if Path Exists in Graph — LC 1971 · Easy
    Task. A graph has nodes numbered 0 to n-1 and undirected edges (each edge works in both
        directions). Decide whether you can walk from `source` to `destination` by following edges.
    Input. `n` — number of nodes; `edges` — a list of `[a, b]` pairs, each a two-way connection
        between nodes a and b; `source`, `destination` — the start and end nodes.
    Output. `True` if a path exists, otherwise `False`.
    Example. `n=3, edges=[[0,1],[1,2],[2,0]], source=0, destination=2` → `True`. `n=6,
        edges=[[0,1],[0,2],[3,5],[5,4],[4,3]], 0 → 5` → `False` (nodes 0,1,2 and nodes 3,4,5 are two
        separate groups).
    Edge cases. `source == destination` → True even with no edges.
    """
    raise NotImplementedError


def num_islands(grid: List[List[str]]) -> int:
    """Number of Islands — LC 200 · Medium
    Task. The grid is a map: `"1"` is land and `"0"` is water. An island is a group of land cells
        connected up, down, left or right (not diagonally). Count the islands.
    Input. `grid` — a list of rows, each row a list of the one-character strings `"1"` and `"0"`.
    Output. The number of islands (an `int`).
    Example. Rows `11000 / 11000 / 00100 / 00011` → `3` (the 2×2 block, the single cell in the
        middle, and the pair at the bottom right).
    """
    raise NotImplementedError


def max_area_of_island(grid: List[List[int]]) -> int:
    """Max Area of Island — LC 695 · Medium
    Task. Same kind of map, but with the integers 1 (land) and 0 (water). Find the size (number of
        cells) of the largest island, where cells are connected up, down, left or right.
    Input. `grid` — a list of rows of integers `0` and `1`.
    Output. The area of the biggest island (an `int`), `0` if there is no land.
    Example. Rows `0110 / 0100 / 0001 / 0011` → `3` (the island at the top has 3 cells; the
        bottom-right one has 3 as well).
    """
    raise NotImplementedError


def can_finish(num_courses: int, prerequisites: List[List[int]]) -> bool:
    """Course Schedule — LC 207 · Medium
    Task. You must take `num_courses` courses, numbered 0 to num_courses-1. A pair `[a, b]` means
        you have to take course `b` BEFORE course `a`. Decide whether it is possible to finish every
        course (this fails when the requirements form a loop, such as a needs b and b needs a).
    Input. `num_courses` — the number of courses; `prerequisites` — a list of `[a, b]` pairs meaning
        b must come before a.
    Output. `True` if all courses can be completed, otherwise `False`.
    Example. `2, [[1,0]]` → `True` (take 0 then 1). `2, [[1,0],[0,1]]` → `False` (each needs the
        other).
    """
    raise NotImplementedError


def find_order(num_courses: int, prerequisites: List[List[int]]) -> List[int]:
    """Course Schedule II — LC 210 · Medium
    Task. Same setup as Course Schedule, but now produce an actual valid order in which to take all
        the courses (every course comes after the courses it requires).
    Input. `num_courses` — the number of courses (numbered 0 to n-1); `prerequisites` — a list of
        `[a, b]` pairs meaning b must come before a.
    Output. A list of all the course numbers in a valid order, or `[]` if it is impossible (a loop).
        Several orders can be right; the test checks that yours is valid.
    Example. `4, [[1,0],[2,0],[3,1],[3,2]]` → `[0,1,2,3]` or `[0,2,1,3]`.
    """
    raise NotImplementedError


def pacific_atlantic(heights: List[List[int]]) -> List[List[int]]:
    """Pacific Atlantic Water Flow — LC 417 · Medium
    Task. The grid holds the height of each cell. Rain on a cell flows to a neighbouring cell (up,
        down, left, right) that is the same height or LOWER. The Pacific ocean touches the top row
        and left column; the Atlantic touches the bottom row and right column. Find every cell from
        which water can flow to BOTH oceans.
    Input. `heights` — a list of rows of non-negative integers.
    Output. A list of `[row, col]` pairs, one for each such cell, in any order.
    Example. The classic 5×5 grid `[[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]` →
        `[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]`.
    """
    raise NotImplementedError


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph(node: Optional["Node"]) -> Optional["Node"]:
    """Clone Graph — LC 133 · Medium
    Task. Make a deep copy of a connected undirected graph: brand-new node objects with the same
        values and the same connections. The copy must not contain any of the original nodes.
    Input. `node` — one node of the graph (use it to reach all the others). Each node has `.val` (an
        int) and `.neighbors` (a list of connected nodes). `None` for an empty graph.
    Output. The copy of the node you were given (the test then walks the copy). The test fails with
        "SHARED NODES WITH ORIGINAL" if any original node is returned or reachable.
    Example. A square of nodes 1–2–3–4–1 → a completely separate copy with the same connections
        (node 1 is connected to 2 and 4, and so on).
    """
    raise NotImplementedError


def oranges_rotting(grid: List[List[int]]) -> int:
    """Rotting Oranges — LC 994 · Medium
    Task. Grid cells: 0 = empty, 1 = fresh orange, 2 = rotten orange. Every minute each rotten
        orange makes its fresh neighbours (up, down, left, right) rotten. How many minutes pass
        until there is no fresh orange left?
    Input. `grid` — a list of rows of integers `0`, `1`, `2`.
    Output. The number of minutes (an `int`); `0` if there is no fresh orange to begin with; `-1` if
        some fresh orange can never rot.
    Example. `[[2,1,1],[1,1,0],[0,1,1]]` → `4`. `[[2,1,1],[0,1,1],[1,0,1]]` → `-1` (the bottom-left
        orange is cut off).
    Edge cases. no fresh oranges → 0 (not −1); no rotten and some fresh → −1.
    """
    raise NotImplementedError


def min_cost_connect_points(points: List[List[int]]) -> int:
    """Min Cost to Connect All Points — LC 1584 · Medium
    Task. Connect all the points so that you can get from any point to any other along the
        connections, at the lowest total cost. Connecting two points costs the Manhattan distance
        |x1 − x2| + |y1 − y2|. (This is a minimum spanning tree.)
    Input. `points` — a list of `[x, y]` pairs.
    Output. The minimum total cost (an `int`).
    Example. `[[0,0],[2,2],[3,10],[5,2],[7,0]]` → `20`.
    """
    raise NotImplementedError


def network_delay_time(times: List[List[int]], n: int, k: int) -> int:
    """Network Delay Time — LC 743 · Medium
    Task. A network has nodes 1 to n. Each entry `[u, v, w]` is a one-way link from u to v that
        takes `w` time units. A signal is sent from node `k`. How long until EVERY node has received
        it?
    Input. `times` — a list of `[u, v, w]` links; `n` — the number of nodes; `k` — the starting
        node. (Note the order: `times, n, k`.)
    Output. The time when the last node receives the signal (an `int`), or `-1` if some node is
        never reached.
    Example. `times=[[2,1,1],[2,3,1],[3,4,1]], n=4, k=2` → `2` (node 4 receives the signal after 2 →
        3 → 4, which takes 1 + 1 = 2).
    """
    raise NotImplementedError


# ---- wrappers ----
def _grid(rows, conv=str):
    return [[conv(c) for c in r] for r in rows]

def _order(n, pre):
    res = find_order(n, pre)
    if not res:
        return []
    if sorted(res) != list(range(n)):
        return "invalid: not a permutation"
    pos = {c: i for i, c in enumerate(res)}
    return "valid" if all(pos[b] < pos[a] for a, b in pre) else "invalid: prerequisite violated"

def _clone(adj):
    if not adj:
        return []
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, ns in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in ns]
    new = clone_graph(nodes[0])
    orig = {id(n) for n in nodes}
    seen, q, out = {}, [new], {}
    while q:
        c = q.pop()
        if id(c) in seen:
            continue
        if id(c) in orig:
            return "SHARED NODES WITH ORIGINAL"
        seen[id(c)] = c
        out[c.val] = sorted(n.val for n in c.neighbors)
        q.extend(c.neighbors)
    return [out[i] for i in sorted(out)]

pts = lambda a, b: sorted(map(tuple, a)) == sorted(map(tuple, b))

if __name__ == "__main__":
    run(
        T("path_exists", valid_path, [((3,[[0,1],[1,2],[2,0]],0,2),True),((6,[[0,1],[0,2],[3,5],[5,4],[4,3]],0,5),False),((1,[],0,0),True)]),
        T("number_of_islands", lambda g: num_islands(_grid(g)), [((["11110","11010","11000","00000"],),1),((["11000","11000","00100","00011"],),3),((["0"],),0),((["1"],),1),((["101","010","101"],),5)]),
        T("max_area_of_island", lambda g: max_area_of_island(_grid(g, int)), [((["0110","0100","0001","0011"],),3),((["00000000"],),0),((["111","010"],),4),((["1"],),1)]),
        T("course_schedule", can_finish, [((2,[[0,1]]),True),((3,[[0,1],[0,2],[1,2]]),True),((4,[[0,1],[0,2],[1,3],[2,3]]),True),((4,[[2,3],[3,2]]),False),((1,[[0,0]]),False),((2,[[1,0]]),True),((2,[[1,0],[0,1]]),False),((3,[]),True),((4,[[1,0],[2,1],[3,2]]),True),((3,[[0,1],[1,2],[2,0]]),False)]),
        T("course_schedule_ii", _order, [((2,[[1,0]]),"valid"),((4,[[1,0],[2,0],[3,1],[3,2]]),"valid"),((1,[]),"valid"),((2,[[1,0],[0,1]]),[])]),
        T("pacific_atlantic", pacific_atlantic, [(([[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]],),[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]),(([[1]],),[[0,0]]),(([[1,1],[1,1]],),[[0,0],[0,1],[1,0],[1,1]])], cmp=pts),
        T("clone_graph", _clone, [(([[2,4],[1,3],[2,4],[1,3]],),[[2,4],[1,3],[2,4],[1,3]]),(([[]],),[[]]),(([],),[]),(([[2],[1]],),[[2],[1]])]),
        T("rotting_oranges", oranges_rotting, [(([[2,1,1],[1,1,0],[0,1,1]],),4),(([[2,1,1],[0,1,1],[1,0,1]],),-1),(([[0,2]],),0),(([[0]],),0),(([[1]],),-1),(([[2,2],[1,1],[0,0],[2,0]],),1)]),
        T("min_cost_connect_points", min_cost_connect_points, [(([[0,0],[2,2],[3,10],[5,2],[7,0]],),20),(([[3,12],[-2,5],[-4,1]],),18),(([[0,0]],),0),(([[0,0],[1,1]],),2)]),
        T("network_delay_time", network_delay_time, [(([[2,1,1],[2,3,1],[3,4,1]],4,2),2),(([[1,2,1]],2,1),1),(([[1,2,1]],2,2),-1),(([[1,2,1],[2,3,2],[1,3,4]],3,1),3)]),
    )
