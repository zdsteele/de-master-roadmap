"""03 Two Pointers  (9 problems)
Theory: converging pointers (sorted input / symmetric structure), same-direction
read/write pointers, and "sort then squeeze" (3Sum). Each step discards at least one
candidate, so O(n) after sorting. Dedup by skipping equal neighbours.
"""
from typing import List
import itertools
from harness import T, fuzz, run, same_unordered


def sorted_squares(nums: List[int]) -> List[int]:
    """Squares of a Sorted Array — LC 977 · Easy
    Task. `nums` is sorted from smallest to largest and may contain negative numbers. Square every
        number, and return the squares sorted from smallest to largest. (Squaring breaks the order:
        -4 squared is bigger than 3 squared. Try to do it in O(n) with two pointers instead of
        sorting again.)
    Input. `nums` — a sorted list of integers (can include negatives).
    Output. A new list with the square of each number, sorted ascending.
    Example. `[-4,-1,0,3,10]` → `[0,1,9,16,100]`.
    Constraints. 1 ≤ n ≤ 10^4.
    Edge cases. all negative; all positive; single element.
    """
    raise NotImplementedError


def reverse_string(s: List[str]) -> None:
    """Reverse String — LC 344 · Easy
    Task. Reverse a list of characters IN PLACE: swap the first with the last, the second with the
        second-to-last, and so on, changing the same list (no copy, O(1) extra memory).
    Input. `s` — a list of one-character strings (changed by your function).
    Output. Nothing to return: reverse `s` itself. The test looks at `s` afterwards.
    Example. `["h","e","l","l","o"]` → `s` becomes `["o","l","l","e","h"]`.
    Edge cases. empty; odd vs even length.
    """
    raise NotImplementedError


def two_sum_ii(numbers: List[int], target: int) -> List[int]:
    """Two Sum II — Input Array Is Sorted — LC 167 · Medium
    Task. Same as Two Sum, but the list is already SORTED, and positions are counted from 1 instead
        of 0. Find the two numbers that add up to `target` and report their positions. Exactly one
        pair works; use only O(1) extra memory (so no dictionary — use two pointers).
    Input. `numbers` — a sorted list of integers; `target` — an integer.
    Output. A list `[i, j]` of two 1-BASED positions with `i < j` and `numbers[i-1] + numbers[j-1]
        == target`.
    Example. `numbers=[2,7,11,15], target=9` → `[1,2]` (2 + 7 is at positions 1 and 2). `[2,3,4], 6`
        → `[1,3]`.
    Edge cases. negatives; duplicates; answer at the extremes. Return 1-based indices!
    """
    raise NotImplementedError


def is_palindrome(s: str) -> bool:
    """Valid Palindrome — LC 125 · Easy
    Task. First clean the text: make everything lowercase and throw away every character that is not
        a letter or digit (spaces, commas, colons...). Then check whether what is left reads the
        same forwards and backwards.
    Input. `s` — a string (may contain spaces and punctuation).
    Output. `True` if the cleaned text is a palindrome, otherwise `False`.
    Example. `"A man, a plan, a canal: Panama"` → `True` (cleaned: `amanaplanacanalpanama`). `"race
        a car"` → `False`. `" "` → `True` (nothing is left after cleaning, and an empty text counts
        as a palindrome).
    """
    raise NotImplementedError


def three_sum(nums: List[int]) -> List[List[int]]:
    """3Sum — LC 15 · Medium
    Task. Find every set of three DIFFERENT positions whose numbers add up to 0. Each set of three
        values should be listed only once (no duplicate triplets, even if the same values appear
        several times in the input).
    Input. `nums` — a list of integers.
    Output. A list of triplets, each a list `[a, b, c]` with `a + b + c == 0`. The order of the
        triplets, and of the numbers inside a triplet, does not matter. `[]` if there are none.
    Example. `[-1,0,1,2,-1,-4]` → `[[-1,-1,2],[-1,0,1]]`.
    Constraints. 3 ≤ n ≤ 3000; values ±10^5.
    Target. O(n²), O(1) extra (ignoring output).
    Edge cases. `[0,0,0,0]` → one triplet; no solution; fewer than 3 elements.
    """
    raise NotImplementedError


def max_area(height: List[int]) -> int:
    """Container With Most Water — LC 11 · Medium
    Task. Each number in `height` is a vertical line standing at x = its index. Pick two of the
        lines to form a container with the x-axis; the water it holds is (distance between the
        lines) × (height of the SHORTER line). Find the largest amount of water any pair can hold.
    Input. `height` — a list of non-negative integers.
    Output. The maximum area as an `int`.
    Example. `[1,8,6,2,5,4,8,3,7]` → `49` (the lines at x=1 and x=8: shorter height 7 × distance 7).
    Constraints. 2 ≤ n ≤ 10^5.
    """
    raise NotImplementedError


def three_sum_closest(nums: List[int], target: int) -> int:
    """3Sum Closest — LC 16 · Medium
    Task. Choose three different numbers from the list so that their sum is as close as possible to
        `target`. Return that SUM (not the three numbers). The problem promises exactly one best
        answer.
    Input. `nums` — a list of integers (at least 3); `target` — an integer.
    Output. The sum of the best three numbers (an `int`).
    Example. `nums=[-1,2,1,-4], target=1` → `2` (-1 + 2 + 1 = 2 is the closest sum to 1).
    Target. O(n²).
    """
    raise NotImplementedError


def four_sum(nums: List[int], target: int) -> List[List[int]]:
    """4Sum — LC 18 · Medium
    Task. Find every set of four DIFFERENT positions whose numbers add up to `target`. Each set of
        four values should be listed only once.
    Input. `nums` — a list of integers; `target` — an integer.
    Output. A list of quadruplets, each a list of four numbers summing to `target`. The order of the
        quadruplets, and of the numbers inside one, does not matter. `[]` if there are none.
    Example. `nums=[1,0,-1,0,-2,2], target=0` → `[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]`.
    Target. O(n³).
    Edge cases. `[2,2,2,2,2], 8`; fewer than 4 numbers.
    """
    raise NotImplementedError


def trap(height: List[int]) -> int:
    """Trapping Rain Water — LC 42 · Hard
    Task. The list is an elevation map: each number is the height of a bar, every bar is 1 wide.
        After it rains, water collects in the dips between taller bars. A bar holds water up to the
        lower of the tallest bars on its left and right, minus its own height. Compute the total
        water trapped.
    Input. `height` — a list of non-negative integers.
    Output. The total units of trapped water (an `int`).
    Example. `[0,1,0,2,1,0,1,3,2,1,2,1]` → `6`. `[4,2,0,3,2,5]` → `9`.
    Constraints. 1 ≤ n ≤ 2·10^4.
    Edge cases. monotonic ramps → 0; a single valley `[2,0,2]` → 2; empty.
    """
    raise NotImplementedError


def _rs(s):
    reverse_string(s); return s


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

# sorted_squares: just square and sort
def _ss_ref(nums):
    return sorted(x * x for x in nums)
def _ss_gen(rng):
    return (sorted(_ints(rng, -6, 6, 1, 8)),)

# reverse_string (wrapper returns the list)
def _rev_ref(s):
    return s[::-1]
def _rev_gen(rng):
    return (list(_word(rng, "abcdef", 0, 8)),)

# two_sum_ii: the one pair that adds up, as 1-based positions
def _tsi_ref(numbers, target):
    return next([a + 1, b + 1] for a in range(len(numbers)) for b in range(a + 1, len(numbers)) if numbers[a] + numbers[b] == target)
def _tsi_gen(rng):
    return _unique_pair(rng, sort=True)

# is_palindrome: clean the text, compare with its reverse. Half the cases are palindromes (spaces, commas, mixed case) with one letter maybe changed.
def _pal_ref(s):
    t = [c.lower() for c in s if c.isalnum()]
    return t == t[::-1]
def _pal_gen(rng):
    if rng.random() < 0.5:
        half = _word(rng, "abAB1", 0, 4)
        s = list(half + _word(rng, " ,.", 0, 1) + half[::-1].swapcase())
        if s and rng.random() < 0.4:
            s[rng.randrange(len(s))] = rng.choice("abc1")
        return ("".join(c + rng.choice(["", ",", " "]) for c in s),)
    return (_word(rng, "aAbB1 ,.", 0, 9),)

# three_sum: every set of three values that adds to 0
def _3s_ref(nums):
    return [list(t) for t in sorted({tuple(sorted(c)) for c in itertools.combinations(nums, 3) if sum(c) == 0})]
def _3s_gen(rng):
    return (_ints(rng, -4, 4, 0, 8),)

# max_area: try every pair of lines
def _area_ref(height):
    return max(min(height[i], height[j]) * (j - i) for i in range(len(height)) for j in range(i + 1, len(height)))
def _area_gen(rng):
    return (_ints(rng, 0, 9, 2, 9),)

# three_sum_closest: the closest of all triple sums (the generator avoids ties, the problem promises one answer)
def _3sc_ref(nums, target):
    return min((sum(c) for c in itertools.combinations(nums, 3)), key=lambda s: abs(s - target))
def _3sc_gen(rng):
    while True:
        nums, target = _ints(rng, -6, 6, 3, 7), rng.randint(-8, 8)
        sums = {sum(c) for c in itertools.combinations(nums, 3)}
        d = min(abs(s - target) for s in sums)
        if len({s for s in sums if abs(s - target) == d}) == 1:
            return (nums, target)

# four_sum: every set of four values that adds to the target
def _4s_ref(nums, target):
    return [list(t) for t in sorted({tuple(sorted(c)) for c in itertools.combinations(nums, 4) if sum(c) == target})]
def _4s_gen(rng):
    return (_ints(rng, -3, 3, 0, 8), rng.randint(-4, 4))

# trap: water above each bar = the lower of the tallest bars on either side, minus its own height
def _trap_ref(height):
    return sum(max(0, min(max(height[:i + 1]), max(height[i:])) - h) for i, h in enumerate(height))
def _trap_gen(rng):
    return (_ints(rng, 0, 5, 0, 9),)


if __name__ == "__main__":
    run(
        T("sorted_squares", sorted_squares, [(([-4,-1,0,3,10],),[0,1,9,16,100]),(([-7,-3,2,3,11],),[4,9,9,49,121]),(([1],),[1]),(([-1],),[1]),(([-5,-3,-2,-1],),[1,4,9,25])] + fuzz(_ss_ref, _ss_gen)),
        T("reverse_string", _rs, [((list("hello"),),list("olleh")),((["a"],),["a"]),(([],),[]),((list("ab"),),list("ba"))] + fuzz(_rev_ref, _rev_gen)),
        T("two_sum_ii", two_sum_ii, [(([2,7,11,15],9),[1,2]),(([2,3,4],6),[1,3]),(([-1,0],-1),[1,2]),(([1,2,3,4,4,9,56,90],8),[4,5])] + fuzz(_tsi_ref, _tsi_gen)),
        T("valid_palindrome", is_palindrome, [(("A man, a plan, a canal: Panama",),True),(("race a car",),False),((" ",),True),(("0P",),False),(("ab_a",),True)] + fuzz(_pal_ref, _pal_gen)),
        T("three_sum", three_sum, [(([-1,0,1,2,-1,-4],),[[-1,-1,2],[-1,0,1]]),(([0,1,1],),[]),(([0,0,0],),[[0,0,0]]),(([0,0,0,0],),[[0,0,0]]),(([-2,0,1,1,2],),[[-2,0,2],[-2,1,1]]),(([],),[])] + fuzz(_3s_ref, _3s_gen), cmp=same_unordered),
        T("container_most_water", max_area, [(([1,8,6,2,5,4,8,3,7],),49),(([1,1],),1),(([4,3,2,1,4],),16),(([1,2,1],),2)] + fuzz(_area_ref, _area_gen)),
        T("three_sum_closest", three_sum_closest, [(([-1,2,1,-4],1),2),(([0,0,0],1),0),(([1,1,1,0],-100),2),(([0,1,2],3),3)] + fuzz(_3sc_ref, _3sc_gen)),
        T("four_sum", four_sum, [(([1,0,-1,0,-2,2],0),[[-2,-1,1,2],[-2,0,0,2],[-1,0,0,1]]),(([2,2,2,2,2],8),[[2,2,2,2]]),(([1,2],3),[]),(([0,0,0,0],0),[[0,0,0,0]])] + fuzz(_4s_ref, _4s_gen), cmp=same_unordered),
        T("trapping_rain_water", trap, [(([0,1,0,2,1,0,1,3,2,1,2,1],),6),(([4,2,0,3,2,5],),9),(([],),0),(([3],),0),(([2,0,2],),2),(([1,2,3,4],),0)] + fuzz(_trap_ref, _trap_gen)),
    )
