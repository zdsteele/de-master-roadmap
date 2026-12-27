"""02 Hashmaps & Sets  (9 problems)
Theory: hash function -> bucket; average O(1) get/put, worst O(n) on collisions; keys must be
hashable (immutable). Counter/defaultdict. A set is a dict without values.
Pattern cues: "have I seen this?", "count frequency", "complement lookup", "canonical key".
"""
from typing import List

import itertools
from harness import T, fuzz, run, same_unordered


def num_jewels_in_stones(jewels: str, stones: str) -> int:
    """Jewels and Stones — LC 771 · Easy
    Task. `jewels` lists the kinds of stones that count as jewels (each letter is one kind; upper
        and lower case are different kinds). `stones` is what you are holding. Count how many of the
        stones you hold are jewels.
    Input. `jewels`, `stones` — two strings of letters.
    Output. An `int`: the number of characters in `stones` that also appear in `jewels`.
    Example. `jewels="aA", stones="aAAbbbb"` → `3` (one `a` and two `A`). `jewels="z", stones="ZZ"`
        → `0` (case matters).
    Constraints. lengths 1–50; letters only; jewels unique.
    Edge cases. no matches; every stone is a jewel.
    """
    raise NotImplementedError



def contains_duplicate(nums: List[int]) -> bool:
    """Contains Duplicate — LC 217 · Easy
    Task. Check whether any number appears more than once in the list.
    Input. `nums` — a list of integers.
    Output. `True` if some value appears at least twice, otherwise `False`.
    Example. `[1,2,3,1]` → `True` (1 appears twice). `[1,2,3,4]` → `False`.
    Constraints. 1 ≤ n ≤ 10^5; |nums[i]| ≤ 10^9.
    Target. O(n) time/space. (Sort first for O(1) extra space, O(n log n).)
    """
    raise NotImplementedError
    


def can_construct(ransom_note: str, magazine: str) -> bool:
    """Ransom Note — LC 383 · Easy
    Task. You want to cut the letters of a ransom note out of a magazine. Each letter in the
        magazine can be used only once. Decide whether the note can be built.
    Input. `ransom_note`, `magazine` — two strings of lowercase letters.
    Output. `True` if every letter of `ransom_note` can be taken from `magazine` (respecting how
        many times each letter occurs), otherwise `False`.
    Example. `("aa","ab")` → `False` (the note needs two a's, the magazine has one). `("aa","aab")`
        → `True`.
    Constraints. lengths 1–10^5; lowercase.
    Target. O(n+m); the count table is ≤ 26 entries → O(1) space.
    """
    raise NotImplementedError


def is_anagram(s: str, t: str) -> bool:
    """Valid Anagram — LC 242 · Easy
    Task. Two words are anagrams if one can be rearranged into the other using exactly the same
        letters, the same number of times each.
    Input. `s`, `t` — two strings.
    Output. `True` if `t` is a rearrangement of `s`, otherwise `False`.
    Example. `("anagram","nagaram")` → `True`. `("rat","car")` → `False`.
    Constraints. lengths up to 5·10^4; lowercase (follow-up: Unicode).
    Edge cases. same letters different multiplicity (`"aab"` vs `"abb"`).
    """
    raise NotImplementedError



def max_number_of_balloons(text: str) -> int:
    """Maximum Number of Balloons — LC 1189 · Easy
    Task. Using the letters of `text`, spell the word `"balloon"` as many times as you can. Each
        letter of `text` can be used once (note `balloon` needs two `l` and two `o`).
    Input. `text` — a string of lowercase letters.
    Output. An `int`: how many complete copies of `"balloon"` you can make (0 if none).
    Example. `"loonbalxballpoon"` → `2`. `"leetcode"` → `0`.
    Constraints. 1 ≤ len ≤ 10^4.
    """
    raise NotImplementedError


def two_sum(nums: List[int], target: int) -> List[int]:
    """Two Sum — LC 1 · Easy
    Task. Find the two numbers in the list that add up to `target`, and report WHERE they are (their
        positions), not their values. There is exactly one such pair, and you may not use the same
        position twice.
    Input. `nums` — a list of integers; `target` — an integer.
    Output. A list of two indices `[i, j]` (0-based) with `nums[i] + nums[j] == target`. The order
        of the two indices does not matter.
    Example. `nums=[2,7,11,15], target=9` → `[0,1]` (2 + 7 = 9). `[3,3], 6` → `[0,1]` (the same
        value at two different positions is fine).
    Constraints. 2 ≤ n ≤ 10^4; one valid answer guaranteed.
    Target. O(n) time/space (brute force is O(n²)).
    Edge cases. duplicates (`[3,3]`), negatives, zeros (`[0,4,3,0]` target 0).
    """
    raise NotImplementedError

    


def is_valid_sudoku(board: List[List[str]]) -> bool:
    """Valid Sudoku — LC 36 · Medium
    Task. Check a partly filled 9×9 Sudoku board. It is valid if no digit 1–9 repeats in any row,
        any column, or any of the nine 3×3 boxes. Only the filled cells are checked; the board does
        not have to be solvable.
    Input. `board` — a 9×9 list of lists of one-character strings; a digit `"1"`–`"9"` or `"."` for
        an empty cell.
    Output. `True` if there is no repeated digit in any row, column or 3×3 box, otherwise `False`.
    Example. The standard LeetCode example board → `True`. If you change its top-left `5` to `8`,
        that `8` now clashes with another 8 in its column and its box → `False`.
    Constraints. `board.length == 9`, each cell a digit or `.`.
    Target. O(81) = O(1).
    """
    raise NotImplementedError

def group_anagrams(strs: List[str]) -> List[List[str]]:
    """Group Anagrams — LC 49 · Medium
    Task. Put words that are anagrams of each other (same letters, rearranged) into the same group.
    Input. `strs` — a list of lowercase words.
    Output. A list of groups, each group a list of words. The order of the groups and the order of
        the words inside a group do not matter.
    Example. `["eat","tea","tan","ate","nat","bat"]` →
        `[["bat"],["nat","tan"],["ate","eat","tea"]]`.
    Constraints. 1 ≤ n ≤ 10^4; length ≤ 100; lowercase.
    Edge cases. `[""]`; single word. Same "canonical key" idea powers GROUP BY dedup in SQL.
    """
    raise NotImplementedError


def majority_element(nums: List[int]) -> int:
    """Majority Element — LC 169 · Easy
    Task. Find the value that appears MORE than half of the time (more than n/2 times). The problem
        guarantees there is one.
    Input. `nums` — a list of integers.
    Output. The majority value (an `int`).
    Example. `[2,2,1,1,1,2,2]` → `2` (it appears 4 times out of 7).
    Constraints. 1 ≤ n ≤ 5·10^4.
    """
    raise NotImplementedError


def longest_consecutive(nums: List[int]) -> int:
    """Longest Consecutive Sequence — LC 128 · Hard
    Task. Find the longest run of consecutive numbers (each one more than the last: 1,2,3,4) that
        can be built from the values in the list. The numbers may be anywhere in the list and in any
        order; duplicates are ignored. Your solution must run in O(n), so sorting is not allowed.
    Input. `nums` — an unsorted list of integers (may be empty).
    Output. The LENGTH of the longest run (an `int`), not the run itself. `0` for an empty list.
    Example. `[100,4,200,1,3,2]` → `4` (the run 1,2,3,4). `[0,3,7,2,5,8,4,6,0,1]` → `9` (0 through
        8).
    Constraints. 0 ≤ n ≤ 10^5; values up to ±10^9.
    Edge cases. empty; duplicates (`[1,2,0,1]` → 3); negatives.
    """
    raise NotImplementedError


def _board(s):
    return [list(r) for r in s.split("/")]

_OK = ("53..7..../6..195.../.98....6./8...6...3/4..8.3..1/7...2...6/.6....28./...419..5/....8..79")
_BAD_COL_BOX = "83" + _OK[2:]                       # 8 duplicates in column 0 and in box 0
_BAD_ROW = "53..7...5" + _OK[9:]                    # two 5s in row 0
_BAD_BOX = _OK.replace(".98....6.", ".98.5..6.")      # extra 5 in row 2 -> duplicates the 5 in box 1 only


def _ts(nums, t):
    return sorted(two_sum(nums, t))


# ---- reference solutions + generators for fuzz() (many extra cases, so a solution that only handles the hand-written ones can't pass)
def _ints(rng, lo, hi, n_lo, n_hi):
    return [rng.randint(lo, hi) for _ in range(rng.randint(n_lo, n_hi))]
def _word(rng, alphabet, n_lo, n_hi):
    return "".join(rng.choice(alphabet) for _ in range(rng.randint(n_lo, n_hi)))
def _count_pairs(nums, target):
    return sum(nums[a] + nums[b] == target for a in range(len(nums)) for b in range(a + 1, len(nums)))
def _unique_pair(rng, sort):
    """A list and a target with EXACTLY one pair adding up to it (the problems promise a single answer)."""
    while True:
        nums = _ints(rng, -5, 9, 2, 8)
        nums = sorted(nums) if sort else nums
        i, j = sorted(rng.sample(range(len(nums)), 2))
        target = nums[i] + nums[j]
        if _count_pairs(nums, target) == 1:
            return nums, target

# num_jewels_in_stones: count each jewel letter in the stones
def _jewels_ref(jewels, stones):
    return sum(stones.count(j) for j in set(jewels))
def _jewels_gen(rng):
    return ("".join(rng.sample("aAbBcC", rng.randint(0, 4))), _word(rng, "aAbBcCd", 0, 10))

# contains_duplicate: compare every pair
def _cd_ref(nums):
    return any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums)))
def _cd_gen(rng):
    return (_ints(rng, -3, 9, 0, 8),)

# can_construct: every letter of the note is available often enough
def _cc_ref(ransom, magazine):
    return all(ransom.count(c) <= magazine.count(c) for c in set(ransom))
def _cc_gen(rng):
    return (_word(rng, "abc", 0, 5), _word(rng, "abc", 0, 9))

# is_anagram: same letters once sorted; the generator mostly makes near-misses (one letter changed, or one extra)
def _ia_ref(s, t):
    return sorted(s) == sorted(t)
def _ia_gen(rng):
    s = _word(rng, "abc", 0, 6)
    t = list(s)
    rng.shuffle(t)
    t, roll = "".join(t), rng.random()
    if roll < 0.4 and t:
        i = rng.randrange(len(t))
        t = t[:i] + rng.choice("abcd") + t[i + 1:]
    elif roll < 0.5:
        t += rng.choice("abc")
    return (s, t)

# max_number_of_balloons: keep taking the letters of "balloon" out of the text until one is missing
def _mb_ref(text):
    n, pool = 0, list(text)
    while True:
        try:
            for c in "balloon":
                pool.remove(c)
        except ValueError:
            return n
        n += 1
def _mb_gen(rng):
    return (_word(rng, "balloonx", 0, 30),)

# two_sum (wrapper returns the sorted indices): the one pair that adds up
def _ts_ref(nums, target):
    return next([a, b] for a in range(len(nums)) for b in range(a + 1, len(nums)) if nums[a] + nums[b] == target)
def _ts_gen(rng):
    return _unique_pair(rng, sort=False)

# valid_sudoku (the wrapper takes the board as a "row/row/..." string): count each digit in every row, column and box
def _sudoku_ref(s):
    grid = [list(r) for r in s.split("/")]
    units = (grid + [[grid[r][c] for r in range(9)] for c in range(9)]
             + [[grid[3 * br + r][3 * bc + c] for r in range(3) for c in range(3)] for br in range(3) for bc in range(3)])
    return all(unit.count(d) <= 1 for unit in units for d in set(unit) - {"."})
def _sudoku_gen(rng):
    digits = list("123456789")
    rng.shuffle(digits)
    grid = [[digits[(r * 3 + r // 3 + c) % 9] for c in range(9)] for r in range(9)]      # a solved board, then blanks...
    for _ in range(rng.randint(30, 70)):
        grid[rng.randrange(9)][rng.randrange(9)] = "."
    if rng.random() < 0.6:                                                                 # ...and often one wrong digit
        grid[rng.randrange(9)][rng.randrange(9)] = rng.choice(digits)
    return ("/".join("".join(row) for row in grid),)

# group_anagrams: put each word in the first group whose first word has the same letters
def _ga_ref(strs):
    groups = []
    for w in strs:
        for g in groups:
            if sorted(g[0]) == sorted(w):
                g.append(w)
                break
        else:
            groups.append([w])
    return groups
def _ga_gen(rng):
    return ([_word(rng, "abc", 0, 4) for _ in range(rng.randint(1, 8))],)

# majority_element: the most common value
def _maj_ref(nums):
    return max(set(nums), key=nums.count)
def _maj_gen(rng):
    n, m = rng.randint(1, 9), rng.randint(0, 3)
    nums = [m] * (n // 2 + 1) + [rng.randint(0, 3) for _ in range(n - n // 2 - 1)]
    rng.shuffle(nums)
    return (nums,)

# longest_consecutive: walk the sorted unique values
def _lc_ref(nums):
    best = run = 0
    prev = None
    for x in sorted(set(nums)):
        run = run + 1 if prev is not None and x == prev + 1 else 1
        best, prev = max(best, run), x
    return best
def _lc_gen(rng):
    return (_ints(rng, -3, 12, 0, 10),)


if __name__ == "__main__":
    run(
        T("jewels_and_stones", num_jewels_in_stones, [(("aA","aAAbbbb"),3),(("z","ZZ"),0),(("",  "abc"),0),(("abc","aabbcc"),6)] + fuzz(_jewels_ref, _jewels_gen)),
        T("contains_duplicate", contains_duplicate, [(([1,2,3,1],),True),(([1,2,3,4],),False),(([],),False),(([1,1,1,3,3,4,3,2,4,2],),True)] + fuzz(_cd_ref, _cd_gen)),
        T("ransom_note", can_construct, [(("a","b"),False),(("aa","ab"),False),(("aa","aab"),True),(("","a"),True),(("abc","cba"),True)] + fuzz(_cc_ref, _cc_gen)),
        T("valid_anagram", is_anagram, [(("anagram","nagaram"),True),(("rat","car"),False),(("a","ab"),False),(("",""),True),(("aab","abb"),False)] + fuzz(_ia_ref, _ia_gen)),
        T("max_balloons", max_number_of_balloons, [(("nlaebolko",),1),(("loonbalxballpoon",),2),(("leetcode",),0),(("balloon",),1),(("balon",),0)] + fuzz(_mb_ref, _mb_gen)),
        T("two_sum", _ts, [(([2,7,11,15],9),[0,1]),(([3,2,4],6),[1,2]),(([3,3],6),[0,1]),(([-1,-2,-3,-4,-5],-8),[2,4]),(([0,4,3,0],0),[0,3])] + fuzz(_ts_ref, _ts_gen)),
        T("valid_sudoku", lambda s: is_valid_sudoku(_board(s)), [((_OK,),True),((_BAD_COL_BOX,),False),((_BAD_ROW,),False),((_BAD_BOX,),False)] + fuzz(_sudoku_ref, _sudoku_gen)),
        T("group_anagrams", group_anagrams, [((["eat","tea","tan","ate","nat","bat"],),[["bat"],["nat","tan"],["ate","eat","tea"]]),(([""],),[[""]]),((["a"],),[["a"]]),((["ab","ba","abc"],),[["ab","ba"],["abc"]])] + fuzz(_ga_ref, _ga_gen), cmp=same_unordered),
        T("majority_element", majority_element, [(([3,2,3],),3),(([2,2,1,1,1,2,2],),2),(([1],),1),(([6,5,5],),5)] + fuzz(_maj_ref, _maj_gen)),
        T("longest_consecutive", longest_consecutive, [(([100,4,200,1,3,2],),4),(([0,3,7,2,5,8,4,6,0,1],),9),(([],),0),(([1,2,0,1],),3),(([5],),1),(([9,1,4,7,3,-1,0,5,8,-1,6],),7)] + fuzz(_lc_ref, _lc_gen)),
    )
