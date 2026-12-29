"""Extra random test cases for the problems whose hand-written lists are short.

EXTRA maps a test name to (answer, inputs): `answer(*args)` is a slow, obviously-correct solution in the same format as the test's
expected value, and `inputs` is either `gen(rng) -> args` or, when there are only a few possible inputs, the list of all of them.
The harness adds these after the hand-written cases. The seed is fixed, so every run tests the same inputs.
(Yes, the answers are in here. Do not read this file before you have solved the problem.)
"""
import copy
import itertools
import random
from collections import Counter

HOW_MANY = 150


def extend(problems):
    for p in problems:
        if p.name not in EXTRA:
            continue
        answer, inputs = EXTRA[p.name]
        if callable(inputs):
            rng = random.Random(p.name)
            inputs = [inputs(rng) for _ in range(HOW_MANY)]
        seen = {repr(a) for a, _ in p.cases}
        more = []
        for args in inputs:
            if repr(args) not in seen:
                seen.add(repr(args))
                more.append((args, answer(*copy.deepcopy(args))))
        p.cases = p.cases + more


# ---------------------------------------------------------------- input helpers
def ints(rng, lo, hi, a, b):
    return [rng.randint(lo, hi) for _ in range(rng.randint(a, b))]


def distinct(rng, lo, hi, a, b):
    return rng.sample(range(lo, hi + 1), rng.randint(a, b))


def word(rng, letters, a, b):
    return "".join(rng.choice(letters) for _ in range(rng.randint(a, b)))


def grid(rng, lo, hi, rows=5, cols=5):
    r, c = rng.randint(1, rows), rng.randint(1, cols)
    return [[rng.randint(lo, hi) for _ in range(c)] for _ in range(r)]


def rotated(rng, a, b):
    nums = sorted(distinct(rng, -30, 30, a, b))
    k = rng.randrange(len(nums))
    return nums[k:] + nums[:k]


# ---------------------------------------------------------------- trees (inside this file a tree is None or (value, left, right))
def make_tree(rng, values):
    if not values:
        return None
    k = rng.randint(0, len(values) - 1)
    return (values[0], make_tree(rng, values[1:1 + k]), make_tree(rng, values[1 + k:]))


def bst(values):
    def insert(t, v):
        if t is None:
            return (v, None, None)
        return (t[0], insert(t[1], v), t[2]) if v < t[0] else (t[0], t[1], insert(t[2], v))
    t = None
    for v in values:
        t = insert(t, v)
    return t


def level(t):
    out, q = [], [t]
    while q:
        n = q.pop(0)
        out.append(None if n is None else n[0])
        if n is not None:
            q += [n[1], n[2]]
    while out and out[-1] is None:
        out.pop()
    return out


def parse(lv):
    if not lv or lv[0] is None:
        return None
    nodes = [[v, None, None] if v is not None else None for v in lv]
    kids = iter(nodes[1:])
    for n in nodes:
        if n is not None:
            n[1], n[2] = next(kids, None), next(kids, None)
    freeze = lambda n: None if n is None else (n[0], freeze(n[1]), freeze(n[2]))
    return freeze(nodes[0])


def rand_tree(rng, lo=-9, hi=9, a=0, b=10):
    return make_tree(rng, ints(rng, lo, hi, a, b))


height = lambda t: 0 if t is None else 1 + max(height(t[1]), height(t[2]))
inorder = lambda t: [] if t is None else inorder(t[1]) + [t[0]] + inorder(t[2])
subtrees = lambda t: [] if t is None else [t] + subtrees(t[1]) + subtrees(t[2])
mirror = lambda t: None if t is None else (t[0], mirror(t[2]), mirror(t[1]))
levels = lambda t: [[n[0] for n in row] for row in iter_levels(t)]


def iter_levels(t):
    row = [t] if t else []
    while row:
        yield row
        row = [c for n in row for c in n[1:] if c]


def path_sums(t):
    if t is None:
        return []
    if t[1] is None and t[2] is None:
        return [t[0]]
    return [t[0] + s for s in path_sums(t[1]) + path_sums(t[2])]


def g_two_trees(rng):
    a = rand_tree(rng, 0, 2, 0, 6)
    b = a if rng.random() < 0.4 else rand_tree(rng, 0, 2, 0, 6)
    return (level(a), level(b))


def g_subtree(rng):
    a = rand_tree(rng, 1, 3, 1, 9)
    b = rng.choice(subtrees(a)) if rng.random() < 0.5 else rand_tree(rng, 1, 3, 1, 3)
    return (level(a), level(b))


def g_symmetric(rng):
    half = rand_tree(rng, 1, 3, 0, 5)
    if rng.random() < 0.5:
        return (level((1, half, mirror(half))),)
    return (level((1, half, mirror(rand_tree(rng, 1, 3, 0, 5)))),)


def g_path_sum(rng):
    t = rand_tree(rng, -5, 5, 0, 9)
    sums = path_sums(t)
    return (level(t), rng.choice(sums) if sums and rng.random() < 0.5 else rng.randint(-10, 10))


def g_bst(rng, a=1, b=10):
    return bst(distinct(rng, -20, 20, a, b))


def g_validate(rng):
    return (level(g_bst(rng) if rng.random() < 0.5 else rand_tree(rng, -5, 5, 1, 7)),)


def g_lca(rng):
    t = g_bst(rng, 2, 10)
    p, q = rng.sample(inorder(t), 2)
    return (level(t), p, q)


def r_lca(lv, p, q):
    t = parse(lv)
    while True:
        if p < t[0] and q < t[0]:
            t = t[1]
        elif p > t[0] and q > t[0]:
            t = t[2]
        else:
            return t[0]


def r_trie(ops):
    words, out = set(), []
    for name, arg in ops:
        if name == "insert":
            words.add(arg)
            out.append(None)
        else:
            out.append(arg in words if name == "search" else any(w.startswith(arg) for w in words))
    return out


def g_trie(rng):
    return ([(rng.choice(["insert", "insert", "search", "starts_with"]), word(rng, "ab", 1, 4)) for _ in range(rng.randint(3, 14))],)


# ---------------------------------------------------------------- arrays, windows, search
windows = lambda s: (s[i:j] for i in range(len(s) + 1) for j in range(i, len(s) + 1))


def g_sorted_target(rng):
    nums = sorted(distinct(rng, -20, 20, 1, 12))
    return (nums, rng.choice(nums) if rng.random() < 0.6 else rng.randint(-25, 25))


def g_bad_version(rng):
    n = rng.choice([rng.randint(1, 60), rng.randint(1, 2 ** 31 - 1)])
    return (n, rng.randint(1, n))


def g_square(rng):
    k = rng.randint(1, 46000)
    return (rng.choice([k * k, k * k + 1, max(1, k * k - 1), rng.randint(1, 200)]),)


def g_matrix_search(rng):
    r, c = rng.randint(1, 4), rng.randint(1, 4)
    flat = sorted(distinct(rng, -30, 30, r * c, r * c))
    return ([flat[i * c:(i + 1) * c] for i in range(r)], rng.choice(flat) if rng.random() < 0.6 else rng.randint(-35, 35))


def g_rot_target(rng):
    nums = rotated(rng, 1, 12)
    return (nums, rng.choice(nums) if rng.random() < 0.6 else rng.randint(-35, 35))


def g_koko(rng):
    piles = ints(rng, 1, 40, 1, 8)
    return (piles, rng.randint(len(piles), len(piles) * 6))


def r_koko(piles, h):
    return next(k for k in range(1, max(piles) + 1) if sum((p + k - 1) // k for p in piles) <= h)


def g_avg(rng):
    nums = ints(rng, -20, 20, 1, 12)
    return (nums, rng.randint(1, len(nums)))


# ---------------------------------------------------------------- heaps and backtracking
def r_stones(stones):
    stones = sorted(stones)
    while len(stones) > 1:
        a, b = stones.pop(), stones.pop()
        if a != b:
            stones = sorted(stones + [a - b])
    return stones[0] if stones else 0


def g_kth(rng):
    nums = ints(rng, -9, 9, 1, 12)
    return (nums, rng.randint(1, len(nums)))


def g_top_k(rng):
    values = distinct(rng, -9, 9, 1, 5)
    counts = rng.sample(range(1, 9), len(values))                 # all different, so the answer is unique
    nums = [v for v, n in zip(values, counts) for _ in range(n)]
    rng.shuffle(nums)
    return (nums, rng.randint(1, len(values)))


def g_k_closest(rng):
    points = {}
    for _ in range(rng.randint(1, 8)):
        x, y = rng.randint(-9, 9), rng.randint(-9, 9)
        points.setdefault(x * x + y * y, [x, y])                   # no two at the same distance, so the answer is unique
    points = list(points.values())
    return (points, rng.randint(1, len(points)))


def g_merge_k(rng):
    return ([sorted(ints(rng, -9, 9, 0, 5)) for _ in range(rng.randint(0, 5))],)


def r_combination_sum(candidates, target):
    out = []

    def go(start, left, chosen):
        if left == 0:
            out.append(chosen)
        for i in range(start, len(candidates)):
            if candidates[i] <= left:
                go(i, left - candidates[i], chosen + [candidates[i]])
    go(0, target, [])
    return out


PHONE = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def r_parens(n):
    out = []
    for spots in itertools.combinations(range(2 * n), n):
        s = "".join("(" if i in spots else ")" for i in range(2 * n))
        if all(s[:i].count("(") >= s[:i].count(")") for i in range(len(s))):
            out.append(s)
    return out


def min_jumps(nums):
    """Fewest jumps to the last index, or None if it cannot be reached."""
    reach, frontier, jumps = {0}, {0}, 0
    while frontier and len(nums) - 1 not in reach:
        frontier = {j for i in frontier for j in range(i + 1, min(i + nums[i], len(nums) - 1) + 1)} - reach
        reach |= frontier
        jumps += 1
    return jumps if len(nums) - 1 in reach else None


def g_jumps(rng):
    while True:
        nums = ints(rng, 0, 4, 1, 12)
        if min_jumps(nums) is not None:
            return (nums,)


def r_word_search(board, target):
    def go(r, c, i, used):
        if not (0 <= r < len(board) and 0 <= c < len(board[0])) or (r, c) in used or board[r][c] != target[i]:
            return False
        return i == len(target) - 1 or any(go(r + dr, c + dc, i + 1, used | {(r, c)}) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return any(go(r, c, 0, frozenset()) for r in range(len(board)) for c in range(len(board[0])))


def g_word_search(rng):
    r, c = rng.randint(1, 3), rng.randint(1, 4)
    return ([[rng.choice("ABC") for _ in range(c)] for _ in range(r)], word(rng, "ABC", 1, 6))


# ---------------------------------------------------------------- graphs
def reachable(n, edges, start):
    seen = {start}
    for _ in range(n):
        seen |= {v for u, v in edges if u in seen} | {u for u, v in edges if v in seen}
    return seen


def g_path(rng):
    n = rng.randint(1, 8)
    edges = [list(e) for e in itertools.combinations(range(n), 2) if rng.random() < 0.2]
    return (n, edges, rng.randrange(n), rng.randrange(n))


def regions(rows):
    """Sizes of the groups of touching '1' cells."""
    land = {(r, c) for r, row in enumerate(rows) for c, v in enumerate(row) if v == "1"}
    sizes = []
    while land:
        todo, size = [land.pop()], 0
        while todo:
            r, c = todo.pop()
            size += 1
            for cell in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if cell in land:
                    land.remove(cell)
                    todo.append(cell)
        sizes.append(size)
    return sizes


def g_land(rng):
    r, c = rng.randint(1, 6), rng.randint(1, 6)
    return (["".join(rng.choice("01") for _ in range(c)) for _ in range(r)],)


def can_order(n, pre):
    done = set()
    for _ in range(n):
        done |= {c for c in range(n) if all(b in done for a, b in pre if a == c)}
    return len(done) == n


def g_courses(rng):
    n = rng.randint(1, 7)
    order = rng.sample(range(n), n)
    pre = [[order[j], order[i]] for i, j in itertools.combinations(range(n), 2) if rng.random() < 0.35]      # no loop yet
    if rng.random() < 0.4 and n > 1:                                                                          # maybe add one that can close a loop
        a, b = rng.sample(range(n), 2)
        if [a, b] not in pre:
            pre.append([a, b])
    rng.shuffle(pre)
    return (n, pre)


def r_pacific(h):
    rows, cols = len(h), len(h[0])

    def ocean(starts):
        seen = set(starts)
        todo = list(seen)
        while todo:
            r, c = todo.pop()
            for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= x < rows and 0 <= y < cols and (x, y) not in seen and h[x][y] >= h[r][c]:
                    seen.add((x, y))
                    todo.append((x, y))
        return seen
    a = ocean([(0, c) for c in range(cols)] + [(r, 0) for r in range(rows)])
    b = ocean([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows)])
    return [list(x) for x in sorted(a & b)]


def g_graph(rng):
    n = rng.randint(1, 7)
    edges = {(rng.randrange(i), i) for i in range(1, n)} | {e for e in itertools.combinations(range(n), 2) if rng.random() < 0.2}
    return ([sorted([b + 1 for a, b in edges if a == i] + [a + 1 for a, b in edges if b == i]) for i in range(n)],)


def r_oranges(g):
    minutes = 0
    while True:
        next_rot = [(r, c) for r, row in enumerate(g) for c, v in enumerate(row) if v == 1 and any(
            0 <= x < len(g) and 0 <= y < len(row) and g[x][y] == 2 for x, y in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)))]
        if not next_rot:
            return -1 if any(1 in row for row in g) else minutes
        for r, c in next_rot:
            g[r][c] = 2
        minutes += 1


def r_connect_points(points):
    d = lambda a, b: abs(a[0] - b[0]) + abs(a[1] - b[1])
    best = {i: d(points[0], p) for i, p in enumerate(points) if i}
    total = 0
    while best:
        i = min(best, key=best.get)
        total += best.pop(i)
        for j in best:
            best[j] = min(best[j], d(points[i], points[j]))
    return total


def g_points(rng):
    return ([list(p) for p in {(rng.randint(-9, 9), rng.randint(-9, 9)) for _ in range(rng.randint(1, 8))}],)


def r_delay(times, n, k):
    dist = {k: 0}
    for _ in range(n):
        for u, v, w in times:
            if u in dist and dist[u] + w < dist.get(v, 10 ** 9):
                dist[v] = dist[u] + w
    return max(dist.values()) if len(dist) == n else -1


def g_delay(rng):
    n = rng.randint(2, 6)
    times = [[u, v, rng.randint(1, 9)] for u, v in itertools.permutations(range(1, n + 1), 2) if rng.random() < 0.35] or [[1, 2, 1]]
    return (times, n, rng.randint(1, n))


# ---------------------------------------------------------------- dynamic programming (answers by trying everything)
def r_fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def r_stairs(cost):
    a, b = 0, 0
    for i in range(2, len(cost) + 1):
        a, b = b, min(b + cost[i - 1], a + cost[i - 2])
    return b


def r_rob(nums):
    return max(sum(nums[i] for i in c) for k in range(len(nums) + 1) for c in itertools.combinations(range(len(nums)), k)
               if all(b - a > 1 for a, b in zip(c, c[1:])))


def r_paths(m, n):
    ways = [1] * n
    for _ in range(m - 1):
        ways = list(itertools.accumulate(ways))
    return ways[-1]


def r_coins(coins, amount):
    best = [0] + [None] * amount
    for a in range(1, amount + 1):
        options = [best[a - c] for c in coins if c <= a and best[a - c] is not None]
        best[a] = min(options) + 1 if options else None
    return -1 if best[amount] is None else best[amount]


def r_lis(nums):
    return max(k for k in range(1, len(nums) + 1) for c in itertools.combinations(nums, k) if all(a < b for a, b in zip(c, c[1:])))


def r_lcs(a, b):
    subs = lambda s: {"".join(c) for k in range(len(s) + 1) for c in itertools.combinations(s, k)}
    return max(map(len, subs(a) & subs(b)))


# ---------------------------------------------------------------- bits and matrices
def r_base7(num):
    n, out = abs(num), ""
    while n:
        n, out = n // 7, str(n % 7) + out
    return ("-" if num < 0 else "") + (out or "0")


def g_single(rng):
    values = distinct(rng, -30, 30, 1, 7)
    nums = values + values[1:]
    rng.shuffle(nums)
    return (nums,)


def square(rng, lo, hi, a=1, b=5):
    n = rng.randint(a, b)
    return [[rng.randint(lo, hi) for _ in range(n)] for _ in range(n)]


def g_toeplitz(rng):
    r, c = rng.randint(1, 5), rng.randint(1, 5)
    diag = ints(rng, 0, 9, r + c, r + c)
    m = [[diag[i - j + c] for j in range(c)] for i in range(r)]
    if rng.random() < 0.5:
        m[rng.randrange(r)][rng.randrange(c)] += 1
    return (m,)


def sorted_grid(rng, r, c):
    m = [[0] * c for _ in range(r)]
    for i in range(r):
        for j in range(c):
            m[i][j] = max(m[i - 1][j] if i else -20, m[i][j - 1] if j else -20) + rng.randint(0, 4)
    return m


def g_search_sorted_grid(rng):
    m = sorted_grid(rng, rng.randint(1, 5), rng.randint(1, 5))
    return (m, rng.choice(rng.choice(m)) if rng.random() < 0.5 else rng.randint(-25, 25))


def r_spiral(n):
    m, r, c, dr, dc = [[0] * n for _ in range(n)], 0, 0, 0, 1
    for v in range(1, n * n + 1):
        m[r][c] = v
        if not (0 <= r + dr < n and 0 <= c + dc < n) or m[r + dr][c + dc]:
            dr, dc = dc, -dr
        r, c = r + dr, c + dc
    return m


def r_zeroes(m):
    rows = {i for i, row in enumerate(m) if 0 in row}
    cols = {j for row in m for j, v in enumerate(row) if v == 0}
    return [[0 if i in rows or j in cols else v for j, v in enumerate(row)] for i, row in enumerate(m)]


def r_diagonals(mat):
    out = []
    for s in range(len(mat) + len(mat[0]) - 1):
        line = [mat[i][s - i] for i in range(len(mat)) if 0 <= s - i < len(mat[0])]
        out += line[::-1] if s % 2 == 0 else line
    return out


def r_life(b):
    near = lambda r, c: sum(b[i][j] for i in range(max(0, r - 1), min(len(b), r + 2)) for j in range(max(0, c - 1), min(len(b[0]), c + 2))) - b[r][c]
    return [[1 if near(r, c) == 3 or (b[r][c] and near(r, c) == 2) else 0 for c in range(len(b[0]))] for r in range(len(b))]


def g_kth_matrix(rng):
    r = rng.randint(1, 5)
    m = sorted_grid(rng, r, r)
    return (m, rng.randint(1, r * r))


# ---------------------------------------------------------------- test name -> (answer, inputs)
EXTRA = {
    # binary search
    "binary_search": (lambda nums, t: nums.index(t) if t in nums else -1, g_sorted_target),
    "search_insert_position": (lambda nums, t: sum(x < t for x in nums), g_sorted_target),
    "first_bad_version": (lambda n, bad: bad, g_bad_version),
    "valid_perfect_square": (lambda n: int(round(n ** 0.5)) ** 2 == n, g_square),
    "search_2d_matrix": (lambda m, t: any(t in row for row in m), g_matrix_search),
    "find_min_rotated": (min, lambda rng: (rotated(rng, 1, 12),)),
    "search_rotated": (lambda nums, t: nums.index(t) if t in nums else -1, g_rot_target),
    "koko_bananas": (r_koko, g_koko),
    # sliding window
    "max_average_subarray": (lambda nums, k: max(sum(nums[i:i + k]) for i in range(len(nums) - k + 1)) / k, g_avg),
    "max_consecutive_ones_iii": (lambda nums, k: max(len(w) for w in windows(nums) if w.count(0) <= k), lambda rng: (ints(rng, 0, 1, 1, 14), rng.randint(0, 4))),
    "longest_substring_no_repeat": (lambda s: max(len(w) for w in windows(s) if len(set(w)) == len(w)), lambda rng: (word(rng, "abcd ", 0, 12),)),
    "longest_repeating_replacement": (lambda s, k: max(len(w) for w in windows(s) if not w or len(w) - max(Counter(w).values()) <= k),
                                      lambda rng: (word(rng, "ABC", 1, 12), rng.randint(0, 4))),
    "min_size_subarray_sum": (lambda t, nums: min((len(w) for w in windows(nums) if sum(w) >= t), default=0), lambda rng: (rng.randint(1, 30), ints(rng, 1, 9, 1, 12))),
    "permutation_in_string": (lambda a, b: any(sorted(w) == sorted(a) for w in windows(b)), lambda rng: (word(rng, "abc", 1, 4), word(rng, "abc", 1, 10))),
    # trees
    "invert_tree": (lambda lv: level(mirror(parse(lv))), lambda rng: (level(rand_tree(rng)),)),
    "max_depth": (lambda lv: height(parse(lv)), lambda rng: (level(rand_tree(rng)),)),
    "balanced_tree": (lambda lv: all(abs(height(n[1]) - height(n[2])) <= 1 for n in subtrees(parse(lv))), lambda rng: (level(rand_tree(rng, 1, 9, 0, 7)),)),
    "diameter": (lambda lv: max((height(n[1]) + height(n[2]) for n in subtrees(parse(lv))), default=0), lambda rng: (level(rand_tree(rng, 1, 9, 1, 11)),)),
    "same_tree": (lambda a, b: parse(a) == parse(b), g_two_trees),
    "symmetric_tree": (lambda lv: parse(lv) == mirror(parse(lv)), g_symmetric),
    "path_sum": (lambda lv, t: t in path_sums(parse(lv)), g_path_sum),
    "subtree_of_another": (lambda a, b: parse(b) in subtrees(parse(a)), g_subtree),
    "level_order": (lambda lv: levels(parse(lv)), lambda rng: (level(rand_tree(rng)),)),
    "average_of_levels": (lambda lv: [sum(r) / len(r) for r in levels(parse(lv))], lambda rng: (level(rand_tree(rng, -20, 20, 1, 12)),)),
    "kth_smallest_bst": (lambda lv, k: inorder(parse(lv))[k - 1], lambda rng: (lambda t: (level(t), rng.randint(1, len(inorder(t)))))(g_bst(rng))),
    "min_abs_diff_bst": (lambda lv: min(b - a for a, b in zip(inorder(parse(lv)), inorder(parse(lv))[1:])), lambda rng: (level(g_bst(rng, 2)),)),
    "validate_bst": (lambda lv: all(a < b for a, b in zip(inorder(parse(lv)), inorder(parse(lv))[1:])), g_validate),
    "lca_bst": (r_lca, g_lca),
    "trie": (r_trie, g_trie),
    # heaps
    "last_stone_weight": (r_stones, lambda rng: (ints(rng, 1, 30, 1, 10),)),
    "kth_largest": (lambda nums, k: sorted(nums, reverse=True)[k - 1], g_kth),
    "top_k_frequent": (lambda nums, k: [v for v, _ in Counter(nums).most_common(k)], g_top_k),
    "k_closest_points": (lambda pts, k: sorted(pts, key=lambda p: p[0] ** 2 + p[1] ** 2)[:k], g_k_closest),
    "merge_k_sorted_lists": (lambda lists: sorted(x for l in lists for x in l), g_merge_k),
    # backtracking
    "subsets": (lambda nums: [list(c) for k in range(len(nums) + 1) for c in itertools.combinations(nums, k)], lambda rng: (distinct(rng, -9, 9, 0, 6),)),
    "permutations": (lambda nums: [list(p) for p in itertools.permutations(nums)], lambda rng: (distinct(rng, -9, 9, 1, 5),)),
    "combinations": (lambda n, k: [list(c) for c in itertools.combinations(range(1, n + 1), k)], [(n, k) for n in range(1, 9) for k in range(1, n + 1)]),
    "combination_sum": (r_combination_sum, lambda rng: (distinct(rng, 2, 12, 1, 4), rng.randint(1, 18))),
    "letter_combinations": (lambda d: ["".join(p) for p in itertools.product(*(PHONE[c] for c in d))] if d else [], lambda rng: (word(rng, "23456789", 1, 3),)),
    "generate_parentheses": (r_parens, [(n,) for n in range(1, 9)]),
    "jump_game_ii": (min_jumps, g_jumps),
    "word_search": (r_word_search, g_word_search),
    # graphs
    "path_exists": (lambda n, edges, a, b: b in reachable(n, edges, a), g_path),
    "number_of_islands": (lambda rows: len(regions(rows)), g_land),
    "max_area_of_island": (lambda rows: max(regions(rows), default=0), g_land),
    "course_schedule": (can_order, g_courses),
    "course_schedule_ii": (lambda n, pre: "valid" if can_order(n, pre) else [], g_courses),
    "pacific_atlantic": (r_pacific, lambda rng: (grid(rng, 1, 5),)),
    "clone_graph": (lambda adj: adj, g_graph),
    "rotting_oranges": (r_oranges, lambda rng: (grid(rng, 0, 2, 4, 4),)),
    "min_cost_connect_points": (r_connect_points, g_points),
    "network_delay_time": (r_delay, g_delay),
    # dynamic programming
    "fibonacci": (r_fib, [(n,) for n in range(31)]),
    "climbing_stairs": (lambda n: r_fib(n + 1), [(n,) for n in range(1, 46)]),
    "min_cost_climbing": (r_stairs, lambda rng: (ints(rng, 0, 20, 2, 12),)),
    "house_robber": (r_rob, lambda rng: (ints(rng, 0, 20, 1, 11),)),
    "unique_paths": (r_paths, [(m, n) for m in range(1, 11) for n in range(1, 11)]),
    "max_subarray": (lambda nums: max(sum(w) for w in windows(nums) if w), lambda rng: (ints(rng, -10, 10, 1, 12),)),
    "jump_game": (lambda nums: min_jumps(nums) is not None, lambda rng: (ints(rng, 0, 3, 1, 12),)),
    "coin_change": (r_coins, lambda rng: (distinct(rng, 1, 12, 1, 4), rng.randint(0, 40))),
    "longest_increasing_subsequence": (r_lis, lambda rng: (ints(rng, -9, 9, 1, 11),)),
    "longest_common_subsequence": (r_lcs, lambda rng: (word(rng, "abcd", 1, 8), word(rng, "abcd", 1, 8))),
    # bits
    "base_7": (r_base7, lambda rng: (rng.choice([rng.randint(-50, 50), rng.randint(-10 ** 7, 10 ** 7)]),)),
    "single_number": (lambda nums: next(x for x in nums if nums.count(x) == 1), g_single),
    "number_of_1_bits": (lambda n: bin(n).count("1"), lambda rng: (rng.choice([rng.randint(0, 64), rng.randint(0, 2 ** 31 - 1)]),)),
    "add_binary": (lambda a, b: bin(int(a, 2) + int(b, 2))[2:], lambda rng: (bin(rng.randint(0, 2 ** rng.randint(1, 40)))[2:], bin(rng.randint(0, 2 ** rng.randint(1, 40)))[2:])),
    # matrix
    "transpose": (lambda m: [list(r) for r in zip(*m)], lambda rng: (grid(rng, -9, 9),)),
    "diagonal_sum": (lambda m: sum(v for i, row in enumerate(m) for j, v in enumerate(row) if i == j or i + j == len(m) - 1), lambda rng: (square(rng, 1, 20, 1, 6),)),
    "flip_and_invert": (lambda m: [[1 - v for v in reversed(row)] for row in m], lambda rng: (square(rng, 0, 1, 1, 6),)),
    "toeplitz": (lambda m: all(m[i][j] == m[i - 1][j - 1] for i in range(1, len(m)) for j in range(1, len(m[0]))), g_toeplitz),
    "search_matrix_ii": (lambda m, t: any(t in row for row in m), g_search_sorted_grid),
    "spiral_matrix_ii": (r_spiral, [(n,) for n in range(1, 13)]),
    "set_zeroes": (r_zeroes, lambda rng: (grid(rng, 0, 6),)),
    "diagonal_traverse": (r_diagonals, lambda rng: (grid(rng, -9, 9),)),
    "game_of_life": (r_life, lambda rng: (grid(rng, 0, 1, 6, 6),)),
    "kth_smallest_matrix": (lambda m, k: sorted(v for row in m for v in row)[k - 1], g_kth_matrix),
}
