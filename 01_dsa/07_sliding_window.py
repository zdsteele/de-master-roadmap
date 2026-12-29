"""07 Sliding Window  (6 problems)
Theory: fixed window = add right, drop left, O(n). Variable window = expand right always,
shrink left WHILE the window is invalid; answer recorded each step. Needs a cheap
validity check -> keep a counter/dict/set updated incrementally.
"""
from typing import List
from harness import T, run


def find_max_average(nums: List[int], k: int) -> float:
    """Maximum Average Subarray I — LC 643 · Easy
    Task. Look at every group of exactly `k` neighbouring numbers (a window that slides along the
        list). Find the window with the highest average.
    Input. `nums` — a list of integers; `k` — the window length (1 ≤ k ≤ len(nums)).
    Output. The highest average as a `float` (the test allows tiny rounding differences).
    Example. `nums=[1,12,-5,-6,50,3], k=4` → `12.75` (the window 12, -5, -6, 50 sums to 51, and 51 /
        4 = 12.75).
    Constraints. 1 ≤ k ≤ n ≤ 10^5.
    Edge cases. all negative (don't start `best` at 0); k = n.
    """
    raise NotImplementedError


def longest_ones(nums: List[int], k: int) -> int:
    """Max Consecutive Ones III — LC 1004 · Medium
    Task. `nums` contains only 0s and 1s. You are allowed to change at most `k` of the 0s into 1s.
        After the changes, how long can a row of consecutive 1s be? (Find the longest stretch that
        contains at most `k` zeros.)
    Input. `nums` — a list of 0s and 1s; `k` — how many zeros you may flip (0 or more).
    Output. The length of the longest possible run of 1s (an `int`).
    Example. `nums=[1,1,1,0,0,0,1,1,1,1,0], k=2` → `6` (positions 5 to 10 are `0,1,1,1,1,0`; flip
        those two 0s and you have six 1s in a row).
    Edge cases. k=0 (plain longest run of ones); array of all zeros.
    """
    raise NotImplementedError


def length_of_longest_substring(s: str) -> int:
    """Longest Substring Without Repeating Characters — LC 3 · Medium
    Task. Find the longest piece of the string (a substring = letters that are next to each other)
        in which no character appears twice.
    Input. `s` — a string (may be empty; may contain spaces).
    Output. The LENGTH of that longest substring (an `int`), not the substring itself.
    Example. `"abcabcbb"` → `3` (`"abc"`). `"pwwkew"` → `3` (`"wke"`; `"pwke"` does not count
        because its letters are not next to each other in `s`).
    Edge cases. empty string; single space; `"dvdf"` → 3.
    """
    raise NotImplementedError


def character_replacement(s: str, k: int) -> int:
    """Longest Repeating Character Replacement — LC 424 · Medium
    Task. You may change up to `k` characters of the string into any uppercase letter you like.
        After the changes, what is the longest stretch of one repeated letter (a substring where all
        characters are the same) you can get?
    Input. `s` — a string of uppercase letters; `k` — the maximum number of characters you may
        replace.
    Output. The length of the longest same-letter substring you can make (an `int`).
    Example. `s="AABABBA", k=1` → `4` (in `AABA` change the `B` into an `A` and you get `AAAA`).
    Edge cases. k=0; k ≥ len.
    """
    raise NotImplementedError


def min_sub_array_len(target: int, nums: List[int]) -> int:
    """Minimum Size Subarray Sum — LC 209 · Medium
    Task. Find the SHORTEST stretch of neighbouring numbers (a contiguous subarray) whose sum is at
        least `target`. All numbers are positive.
    Input. `target` — a positive integer; `nums` — a list of positive integers. (Note the order:
        `target` comes first.)
    Output. The length of the shortest such subarray (an `int`), or `0` if even the whole list does
        not reach `target`.
    Example. `target=7, nums=[2,3,1,2,4,3]` → `2` (`[4,3]` sums to 7).
    Edge cases. total sum < target → 0; one element ≥ target → 1.
    """
    raise NotImplementedError


def check_inclusion(s1: str, s2: str) -> bool:
    """Permutation in String — LC 567 · Medium
    Task. Check whether some piece of `s2` (a substring, letters next to each other) is a
        rearrangement (permutation) of all the letters of `s1`.
    Input. `s1`, `s2` — two strings of lowercase letters.
    Output. `True` if `s2` contains a substring that uses exactly the letters of `s1`, otherwise
        `False`.
    Example. `s1="ab", s2="eidbaooo"` → `True` (`"ba"` is inside). `s2="eidboaoo"` → `False`.
    Edge cases. `len(s1) > len(s2)` → False.
    """
    raise NotImplementedError


approx = lambda a, b: abs(a - b) < 1e-5

if __name__ == "__main__":
    run(
        T("max_average_subarray", find_max_average, [(([1,12,-5,-6,50,3],4),12.75),(([5],1),5.0),(([0,4,0,3,2],1),4.0),(([-1],1),-1.0)], cmp=approx),
        T("max_consecutive_ones_iii", longest_ones, [(([1,1,1,0,0,0,1,1,1,1,0],2),6),(([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1],3),10),(([0],0),0),(([1,1],0),2),(([0,0],1),1)]),
        T("longest_substring_no_repeat", length_of_longest_substring, [(("abcabcbb",),3),(("bbbbb",),1),(("pwwkew",),3),(("",),0),((" ",),1),(("dvdf",),3),(("abba",),2)]),
        T("longest_repeating_replacement", character_replacement, [(("ABAB",2),4),(("AABABBA",1),4),(("A",0),1),(("ABC",0),1),(("AAAA",2),4)]),
        T("min_size_subarray_sum", min_sub_array_len, [((7,[2,3,1,2,4,3]),2),((4,[1,4,4]),1),((11,[1]*8),0),((15,[1,2,3,4,5]),5),((3,[1,1]),0)]),
        T("permutation_in_string", check_inclusion, [(("ab","eidbaooo"),True),(("ab","eidboaoo"),False),(("a","a"),True),(("abc","ab"),False),(("adc","dcda"),True)]),
    )
