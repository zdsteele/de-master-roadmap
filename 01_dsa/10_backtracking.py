"""10 Recursive Backtracking  (8 problems)
Theory: build a candidate incrementally -> recurse -> UNDO the choice (choose / explore /
un-choose). Draw the decision tree first: what is a "level", what are the branches, when do
you prune. Copy the path (path[:]) when recording a result. Complexity is usually exponential
(2^n subsets, n! permutations) - say so out loud in interviews.
"""
from typing import List
from harness import T, run, same_unordered


def subsets(nums: List[int]) -> List[List[int]]:
    """Subsets — LC 78 · Medium
    Task. List every possible subset of the numbers (every way to pick none, some or all of them),
        including the empty subset. The numbers are all different.
    Input. `nums` — a list of distinct integers.
    Output. A list of subsets, each subset a list of numbers. The order of the subsets and of the
        numbers inside each does not matter. There must be 2^n subsets.
    Example. `[1,2,3]` → `[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]`.
    """
    raise NotImplementedError


def permute(nums: List[int]) -> List[List[int]]:
    """Permutations — LC 46 · Medium
    Task. List every possible ordering (permutation) of the numbers. The numbers are all different.
    Input. `nums` — a list of distinct integers.
    Output. A list of all n! orderings, each a list of the same numbers. The order of the orderings
        does not matter.
    Example. `[1,2,3]` → six lists: `[1,2,3]`, `[1,3,2]`, `[2,1,3]`, `[2,3,1]`, `[3,1,2]`,
        `[3,2,1]`.
    """
    raise NotImplementedError


def combine(n: int, k: int) -> List[List[int]]:
    """Combinations — LC 77 · Medium
    Task. Choose `k` different numbers from `1, 2, ..., n`. List every possible choice. The order
        inside a choice does not matter, so `[1,2]` and `[2,1]` are the same choice and must appear
        only once.
    Input. `n` — the numbers are 1 to n; `k` — how many to choose.
    Output. A list of combinations, each a list of `k` numbers. The order of the combinations (and
        of the numbers inside each) does not matter.
    Example. `n=4, k=2` → `[[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]`.
    """
    raise NotImplementedError


def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
    """Combination Sum — LC 39 · Medium
    Task. Find every combination of the candidate numbers that adds up to `target`. You may use the
        same candidate as many times as you like. Two combinations are the same if they use the same
        numbers the same number of times (`[2,3]` and `[3,2]` are one combination).
    Input. `candidates` — a list of distinct positive integers; `target` — a positive integer.
    Output. A list of combinations, each a list of numbers adding up to `target`. Order does not
        matter. `[]` if no combination works.
    Example. `candidates=[2,3,6,7], target=7` → `[[2,2,3],[7]]`. `candidates=[2], target=1` → `[]`.
    Edge cases. no combination (`[2], 1` → `[]`).
    """
    raise NotImplementedError


def letter_combinations(digits: str) -> List[str]:
    """Letter Combinations of a Phone Number — LC 17 · Medium
    Task. Like an old phone keypad: 2=abc, 3=def, 4=ghi, 5=jkl, 6=mno, 7=pqrs, 8=tuv, 9=wxyz. Given
        some digits, list every text you could type by choosing one letter for each digit.
    Input. `digits` — a string of digits `2`–`9` (may be empty).
    Output. A list of strings, one letter per digit, in any order. An empty input gives `[]`.
    Example. `"23"` → `["ad","ae","af","bd","be","bf","cd","ce","cf"]`.
    """
    raise NotImplementedError


def generate_parenthesis(n: int) -> List[str]:
    """Generate Parentheses — LC 22 · Medium
    Task. List every correct (well-formed) string made of exactly `n` pairs of round brackets.
        Correct means every `(` is closed by a later `)` and you never close more than you opened.
    Input. `n` — the number of pairs.
    Output. A list of strings of length 2n, in any order.
    Example. `n=3` → `["((()))","(()())","(())()","()(())","()()()"]`.
    """
    raise NotImplementedError


def jump_game_ii(nums: List[int]) -> int:
    """Jump Game II — LC 45 · Medium
    Task. You start at index 0. `nums[i]` is the farthest you can jump forward from position `i`
        (you may also jump any shorter distance). Find the smallest number of jumps needed to reach
        the last index. The last index can always be reached.
    Input. `nums` — a list of non-negative integers.
    Output. The minimum number of jumps (an `int`; `0` if you are already at the last index).
    Example. `[2,3,1,1,4]` → `2` (jump 1 step to the 3, then 3 steps to the end).
    Edge cases. `[0]` → 0; length-1 array.
    """
    raise NotImplementedError


def exist(board: List[List[str]], word: str) -> bool:
    """Word Search — LC 79 · Medium
    Task. Can you spell `word` by walking through the grid of letters? Start at any cell, and each
        next letter must be in a cell directly above, below, left or right of the previous one (no
        diagonals). A cell may be used only once in one path.
    Input. `board` — a grid (list of rows) of one-letter strings; `word` — the string to find.
    Output. `True` if the word can be traced, otherwise `False`.
    Example. With the board `ABCE / SFCS / ADEE` (three rows): `"ABCCED"` → `True`; `"SEE"` →
        `True`; `"ABCB"` → `False` (it would reuse the same `B`).
    Edge cases. `[["a","a"]], "aaa"` → False (can't reuse).
    """
    raise NotImplementedError


tuples_eq = lambda a, b: sorted(map(tuple, a)) == sorted(map(tuple, b))
strs_eq = lambda a, b: sorted(a) == sorted(b)
B = [list("ABCE"), list("SFCS"), list("ADEE")]

if __name__ == "__main__":
    run(
        T("subsets", subsets, [(([1,2,3],),[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]),(([0],),[[],[0]]),(([],),[[]])], cmp=same_unordered),
        T("permutations", permute, [(([1,2,3],),[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]),(([0,1],),[[0,1],[1,0]]),(([1],),[[1]])], cmp=tuples_eq),
        T("combinations", combine, [((4,2),[[2,4],[3,4],[2,3],[1,2],[1,3],[1,4]]),((1,1),[[1]]),((3,3),[[1,2,3]])], cmp=same_unordered),
        T("combination_sum", combination_sum, [(([2,3,6,7],7),[[2,2,3],[7]]),(([2,3,5],8),[[2,2,2,2],[2,3,3],[3,5]]),(([2],1),[])], cmp=same_unordered),
        T("letter_combinations", letter_combinations, [(("23",),["ad","ae","af","bd","be","bf","cd","ce","cf"]),(("",),[]),(("2",),["a","b","c"])], cmp=strs_eq),
        T("generate_parentheses", generate_parenthesis, [((3,),["((()))","(()())","(())()","()(())","()()()"]),((1,),["()"]),((2,),["(())","()()"])], cmp=strs_eq),
        T("jump_game_ii", jump_game_ii, [(([2,3,1,1,4],),2),(([2,3,0,1,4],),2),(([0],),0),(([1,2,3],),2),(([1,1,1,1],),3)]),
        T("word_search", exist, [((B,"ABCCED"),True),((B,"SEE"),True),((B,"ABCB"),False),(([["a"]],"a"),True),(([["a","b"]],"ba"),True),(([["a","a"]],"aaa"),False)]),
    )
