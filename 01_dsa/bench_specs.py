"""How to scale each problem up, for the dashboard's Complexity button (see bench.py).

For every problem function there is one `spec(...)`: a generator `gen(n, rng)` that builds a size-n input (the args tuple for the real function), the
complexity the problem is aiming for, and how big n may get. The inputs are WORST-CASE-ish on purpose (an answer that hides at the very end, all values
distinct, ...) so that an early exit can't make a slow solution look fast.

  time   = the target time complexity, in terms of n          space = the target EXTRA space (the returned value itself is not counted)
  Classes: "1", "log n", "n", "n log n", "n^2", "n^3", "2^n"

Problems that are not listed here have no Complexity button yet (add a spec and they get one).
"""


class spec:
    def __init__(self, gen, time, space, label, n0=64, nmax=1 << 17, note=""):
        self.gen, self.time, self.space, self.label, self.n0, self.nmax, self.note = gen, time, space, label, n0, nmax, note


class fixed:
    """The input has a fixed size (nothing to scale), so there is no curve to draw."""
    def __init__(self, why):
        self.why = why


SORT = "Sorting a list in place still needs up to O(n) scratch memory in Python, so O(n) extra space is what to expect here."
_ALPHA = "abcdefghijklmnopqrstuvwxyz"
ints = lambda rng, n, lo=-10**5, hi=10**5: [rng.randint(lo, hi) for _ in range(n)]
word = lambda rng, n, alphabet=_ALPHA: "".join(rng.choice(alphabet) for _ in range(n))
sorted_with_dups = lambda rng, n: sorted(rng.randint(0, 9) for _ in range(n))                 # few distinct values: lots of extra copies to remove


def _shuffled(rng, xs):
    xs = list(xs)
    rng.shuffle(xs)
    return xs


def _two_sum_end(rng, n):
    """The only pair that works sits at the very end, so every solution has to look at everything."""
    return (list(range(n - 2)) + [10**9, 10**9 + 1], 2 * 10**9 + 1)


def _intervals(n, rng):
    return ([[s, s + rng.randint(0, 3)] for s in (rng.randint(0, 4 * n) for _ in range(n))],)


def _grid(n, rng):
    side = max(1, int(n ** 0.5))
    return ([[r * side + c for c in range(side)] for r in range(side)],)


def _square(n, rng):
    return ([[rng.randint(0, 9) for _ in range(n)] for _ in range(n)],)


def _merge_arrays(n, rng):
    return (sorted(ints(rng, n)) + [0] * n, n, sorted(ints(rng, n)), n)


def _palindrome(n, rng):
    half = word(rng, n // 2, _ALPHA + "0123456789")
    return (half + ", " + half[::-1],)


def _majority(n, rng):
    """Every other value is DIFFERENT (a hash map has to hold n/2 keys) and the majority value comes last (a counting solution cannot stop early)."""
    return (_shuffled(rng, range(100, 100 + n - n // 2 - 1)) + [7] * (n // 2 + 1),)


def _two_sum_ii(n, rng):
    """Exactly ONE pair adds up to the target (as the problem promises), and two pointers only meet it after walking all the way in from both ends.
    Left half i*h, right half BIG+j (j < h): a sum BIG + i*h + j identifies (i, j) uniquely. A random sorted list has MANY pairs that hit the
    target, so a solution would stop after a few steps and look O(log n)."""
    h = max(1, n // 2)
    big = h * h + 10
    xs = [i * h for i in range(h)] + [big + j for j in range(h)]
    return (xs, big + (h - 1) * h)


def _ransom(n, rng):
    note = word(rng, n)
    return (note, "".join(_shuffled(rng, note)))                  # the note CAN be built, so the scan cannot stop at the first missing letter


SPECS = {
    # ---- 01_arrays_strings.py
    "find_closest_number": spec(lambda n, r: (ints(r, n),), "n", "1", "n = len(nums)"),
    "merge_alternately": spec(lambda n, r: (word(r, n), word(r, n)), "n", "n", "n = length of each word"),
    "roman_to_int": spec(lambda n, r: ("MCMXCIV" * (n // 7 + 1),), "n", "1", "n = len(s)"),
    "is_subsequence": spec(lambda n, r: ("a" * (n // 2) + "b", "a" * n), "n", "1", "n = len(t); s is not a subsequence, so all of t is read", nmax=1 << 15),
    "max_profit": spec(lambda n, r: (ints(r, n, 0, 10**4),), "n", "1", "n = len(prices)"),
    "longest_common_prefix": spec(lambda n, r: (["a" * n] * 10,), "n", "1", "n = length of each of 10 equal words"),
    "summary_ranges": spec(lambda n, r: (sorted(r.sample(range(2 * n), n)),), "n", "1", "n = len(nums)"),
    "remove_duplicates": spec(lambda n, r: (sorted_with_dups(r, n),), "n", "1", "n = len(nums)"),
    "remove_element": spec(lambda n, r: (ints(r, n, 0, 9), 5), "n", "1", "n = len(nums)"),
    "merge_sorted_array": spec(_merge_arrays, "n", "1", "n = m = len(nums2)"),
    "max_profit_ii": spec(lambda n, r: (ints(r, n, 0, 10**4),), "n", "1", "n = len(prices)"),
    "remove_duplicates_ii": spec(lambda n, r: (sorted_with_dups(r, n),), "n", "1", "n = len(nums)"),
    "sort_colors": spec(lambda n, r: (ints(r, n, 0, 2),), "n", "1", "n = len(nums)"),
    "product_except_self": spec(lambda n, r: ([r.choice([-1, 1]) for _ in range(n)],), "n", "1", "n = len(nums)"),
    "h_index": spec(lambda n, r: (ints(r, n, 0, n),), "n log n", "n", "n = len(citations)"),
    "merge_intervals": spec(_intervals, "n log n", "n", "n = number of intervals"),
    "spiral_order": spec(_grid, "n", "1", "n = number of cells (a square grid)"),
    "zigzag_convert": spec(lambda n, r: (word(r, n), 4), "n", "n", "n = len(s), 4 rows"),
    "rotate_image": spec(_square, "n^2", "1", "n = side length of the n×n matrix", n0=8, nmax=1 << 10),

    # ---- 02_hashmaps_sets.py
    "num_jewels_in_stones": spec(lambda n, r: (_ALPHA, word(r, n, _ALPHA + _ALPHA.upper())), "n", "1", "n = len(stones)"),
    "contains_duplicate": spec(lambda n, r: (_shuffled(r, range(n)),), "n", "n", "n = len(nums), all distinct (no early exit)"),
    "can_construct": spec(_ransom, "n", "1", "n = length of each string; the note can be built from the magazine"),
    "is_anagram": spec(lambda n, r: (lambda s: (s, "".join(_shuffled(r, s))))(word(r, n)), "n", "1", "n = len(s)"),
    "max_number_of_balloons": spec(lambda n, r: (word(r, n, "balon"),), "n", "1", "n = len(text)"),
    "two_sum": spec(lambda n, r: _two_sum_end(r, n), "n", "n", "n = len(nums), the pair sits at the very end", nmax=1 << 15),
    "is_valid_sudoku": fixed("The input is always a 9×9 board, so there is nothing to scale: it is O(1) by definition."),
    "group_anagrams": spec(lambda n, r: ([word(r, 8) for _ in range(n)],), "n", "n", "n = number of words (8 letters each)", nmax=1 << 15),
    "majority_element": spec(_majority, "n", "1", "n = len(nums); all other values distinct, the majority value comes last"),
    "longest_consecutive": spec(lambda n, r: (_shuffled(r, range(n)),), "n", "n", "n = len(nums), one long run (worst case for a counting walk)", nmax=1 << 15),

    # ---- 03_two_pointers.py
    "sorted_squares": spec(lambda n, r: (sorted(ints(r, n)),), "n", "1", "n = len(nums)"),
    "reverse_string": spec(lambda n, r: (list(word(r, n)),), "n", "1", "n = len(s)"),
    "two_sum_ii": spec(_two_sum_ii, "n", "1", "n = len(numbers), exactly one pair; the pointers must walk all the way in"),
    "is_palindrome": spec(_palindrome, "n", "1", "n = len(s), a true palindrome (no early exit)"),
    "three_sum": spec(lambda n, r: (ints(r, n, -10**9, 10**9),), "n^2", "n", "n = len(nums)", n0=16, nmax=1 << 12, note=SORT),
    "max_area": spec(lambda n, r: (ints(r, n, 1, 10**4),), "n", "1", "n = len(height)"),
    "three_sum_closest": spec(lambda n, r: (ints(r, n, -10**9, 10**9), 0), "n^2", "n", "n = len(nums)", n0=16, nmax=1 << 12, note=SORT),
    "four_sum": spec(lambda n, r: (ints(r, n, -10**9, 10**9), 0), "n^3", "n", "n = len(nums)", n0=8, nmax=1 << 9, note=SORT),
    "trap": spec(lambda n, r: (ints(r, n, 0, 10**4),), "n", "1", "n = len(height)"),
}
