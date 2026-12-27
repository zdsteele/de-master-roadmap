"""14 Matrix / 2D grids  (10 problems)
Theory: a matrix is a list of rows, so `m[r][c]` = row r, column c; `len(m)` = rows, `len(m[0])` = columns
(not always equal!). Most bugs here are swapped r/c, off-by-one boundaries, and mutating while you still need
the old value. Useful tools: `zip(*m)` (transpose), index arithmetic, a 4/8-direction list, shrinking boundaries,
using the matrix's own first row/column as scratch space.
Also matrix problems, but filed elsewhere: spiral_order and rotate_image (01_arrays_strings), search_matrix (06_binary_search).
Each function's docstring is its problem statement. In-place problems are wrapped so the test sees the final matrix.
"""
from typing import List

from harness import T, run


def transpose(matrix: List[List[int]]) -> List[List[int]]:
    """Transpose Matrix — LC 867 · Easy
    Task. Flip the matrix over its diagonal: rows become columns and columns become rows, so
        `result[c][r] = matrix[r][c]`. The matrix does not have to be square (a 2×3 matrix becomes
        3×2).
    Input. `matrix` — a list of rows of integers.
    Output. A NEW matrix (list of lists) that is the transpose.
    Example. `[[1,2,3],[4,5,6]]` → `[[1,4],[2,5],[3,6]]`.
    Constraints. 1 ≤ rows, cols ≤ 1000.
    Edge cases. a single row; a single column; 1×1.
    """
    raise NotImplementedError


def diagonal_sum(mat: List[List[int]]) -> int:
    """Matrix Diagonal Sum — LC 1572 · Easy
    Task. Add up the numbers on the main diagonal (top-left to bottom-right) and on the other
        diagonal (top-right to bottom-left). If a cell lies on both (the centre of an odd-sized
        matrix), count it only once.
    Input. `mat` — a square n×n matrix (list of rows of integers).
    Output. The total (an `int`).
    Example. `[[1,2,3],[4,5,6],[7,8,9]]` → `25` (1+5+9 and 3+5+7, with the shared 5 counted once =
        1+5+9+3+7).
    Constraints. n × n, 1 ≤ n ≤ 100.
    Target. O(n).
    Edge cases. 1×1; even n (no shared centre).
    """
    raise NotImplementedError


def flip_and_invert_image(image: List[List[int]]) -> List[List[int]]:
    """Flipping an Image — LC 832 · Easy
    Task. The matrix is square and contains only 0s and 1s. For each row do two things: reverse the
        row (flip it horizontally), then swap every bit (0 becomes 1, 1 becomes 0).
    Input. `image` — an n×n matrix of 0s and 1s.
    Output. The resulting matrix (list of lists).
    Example. `[[1,1,0],[1,0,1],[0,0,0]]` → `[[1,0,0],[0,1,0],[1,1,1]]` (row `1,1,0` → reversed
        `0,1,1` → inverted `1,0,0`).
    Constraints. n × n, 1 ≤ n ≤ 20.
    Edge cases. 1×1; all ones.
    """
    raise NotImplementedError


def is_toeplitz(matrix: List[List[int]]) -> bool:
    """Toeplitz Matrix — LC 766 · Easy
    Task. A matrix is Toeplitz if every diagonal that runs from top-left to bottom-right has the
        same number all along it (each cell equals the cell diagonally up and to its left).
    Input. `matrix` — a list of rows of integers (not necessarily square).
    Output. `True` if the matrix is Toeplitz, otherwise `False`.
    Example. `[[1,2,3,4],[5,1,2,3],[9,5,1,2]]` → `True`. `[[1,2],[2,2]]` → `False` (the diagonal 1,
        2 is not constant).
    Constraints. 1 ≤ rows, cols ≤ 20.
    Edge cases. single row or single column (always True); non-square.
    """
    raise NotImplementedError


def search_matrix_ii(matrix: List[List[int]], target: int) -> bool:
    """Search a 2D Matrix II — LC 240 · Medium
    Task. Each row is sorted left to right and each column is sorted top to bottom. (Unlike the
        previous matrix problem, rows are NOT chained: a row's first value can be smaller than the
        previous row's last value.) Find whether `target` is in the matrix, in about O(rows + cols)
        time.
    Input. `matrix` — a list of rows of integers, sorted as described; `target` — an integer.
    Output. `True` if `target` is in the matrix, otherwise `False`.
    Example. On the 5×5 LeetCode matrix
        `[[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24],[18,21,23,26,30]]`: target `5`
        → `True`; target `20` → `False`.
    Constraints. 1 ≤ rows, cols ≤ 300.
    Target. O(rows + cols).
    Edge cases. 1×1; target in the last row only.
    """
    raise NotImplementedError


def generate_matrix(n: int) -> List[List[int]]:
    """Spiral Matrix II — LC 59 · Medium
    Task. Build an n×n matrix containing the numbers 1 to n² written in a clockwise spiral that
        starts at the top-left corner and winds inward.
    Input. `n` — the side length.
    Output. The n×n matrix (list of lists).
    Example. `3` → `[[1,2,3],[8,9,4],[7,6,5]]`.
    Constraints. 1 ≤ n ≤ 20.
    Edge cases. n = 1; even n.
    """
    raise NotImplementedError


def set_zeroes(matrix: List[List[int]]) -> None:
    """Set Matrix Zeroes — LC 73 · Medium
    Task. If any cell of the matrix is 0, turn its ENTIRE row and its ENTIRE column into zeros. Do
        it IN PLACE (edit the same matrix). Only the zeros that were there at the start count: zeros
        you create must not spread further.
    Input. `matrix` — a list of rows of integers (changed by your function).
    Output. Nothing to return: change `matrix` itself. The test looks at it afterwards.
    Example. `[[1,1,1],[1,0,1],[1,1,1]]` → `matrix` becomes `[[1,0,1],[0,0,0],[1,0,1]]`.
    Constraints. 1 ≤ rows, cols ≤ 200.
    Target. O(1) extra space is the stretch goal; O(rows + cols) is fine to start.
    Edge cases. a zero in the first row or first column; zeros that appear because of earlier
        zeroing must not spread further.
    """
    raise NotImplementedError


def find_diagonal_order(mat: List[List[int]]) -> List[int]:
    """Diagonal Traverse — LC 498 · Medium
    Task. Read the matrix along its anti-diagonals in a zig-zag: start at the top-left and go
        UP-right along the first diagonal, then DOWN-left along the next one, then up-right again,
        and so on, alternating.
    Input. `mat` — a list of rows of integers (not necessarily square).
    Output. A flat list with all the elements in that order.
    Example. `[[1,2,3],[4,5,6],[7,8,9]]` → `[1,2,4,7,5,3,6,8,9]`.
    Constraints. 1 ≤ rows, cols ≤ 100; not necessarily square.
    Edge cases. a single row; a single column; wide and tall matrices.
    """
    raise NotImplementedError


def game_of_life(board: List[List[int]]) -> None:
    """Game of Life — LC 289 · Medium
    Task. Conway's Game of Life. Each cell is alive (1) or dead (0) and has up to 8 neighbours
        (including diagonals). Compute the next generation IN PLACE. All cells change at the same
        moment, so use the OLD values when counting neighbours. Rules: a live cell with fewer than 2
        or more than 3 live neighbours dies; a live cell with 2 or 3 live neighbours stays alive; a
        dead cell with exactly 3 live neighbours becomes alive.
    Input. `board` — a list of rows of 0s and 1s (changed by your function).
    Output. Nothing to return: change `board` itself. The test looks at it afterwards.
    Example. `[[0,1,0],[0,0,1],[1,1,1],[0,0,0]]` → `board` becomes
        `[[0,0,0],[1,0,1],[0,1,1],[0,1,0]]`.
    Constraints. 1 ≤ rows, cols ≤ 25.
    Edge cases. border cells (fewer neighbours); 1×1; a cell's change must not affect its
        neighbours' counts in the same step.
    """
    raise NotImplementedError


def kth_smallest(matrix: List[List[int]], k: int) -> int:
    """Kth Smallest Element in a Sorted Matrix — LC 378 · Medium
    Task. In the n×n matrix every row is sorted left to right and every column is sorted top to
        bottom. Find the k-th smallest number in the whole matrix, counting duplicates and starting
        from 1. (Better than flattening and sorting: use a heap, or binary search on the value.)
    Input. `matrix` — an n×n list of rows of integers, sorted as described; `k` — which smallest (1
        = the smallest).
    Output. The k-th smallest value (an `int`).
    Example. `matrix=[[1,5,9],[10,11,13],[12,13,15]], k=8` → `13` (sorted: 1,5,9,10,11,12,13,13,15 —
        the 8th is 13).
    Constraints. 1 ≤ n ≤ 300; 1 ≤ k ≤ n².
    Target. better than flattening and sorting: O(n·log(n)) with a heap, or O(n·log(max−min)) with
        binary search on the value.
    Edge cases. k = 1; k = n²; duplicate values.
    """
    raise NotImplementedError


def _inplace(fn):
    def run_it(m):
        fn(m)
        return m
    return run_it


_LC240 = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]

if __name__ == "__main__":
    run(
        T("transpose", transpose, [(([[1, 2, 3], [4, 5, 6]],), [[1, 4], [2, 5], [3, 6]]), (([[1, 2], [3, 4]],), [[1, 3], [2, 4]]), (([[1, 2, 3]],), [[1], [2], [3]]), (([[1], [2], [3]],), [[1, 2, 3]]), (([[7]],), [[7]])]),
        T("diagonal_sum", diagonal_sum, [(([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), 25), (([[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]],), 8), (([[5]],), 5), (([[1, 2], [3, 4]],), 10)]),
        T("flip_and_invert", flip_and_invert_image, [(([[1, 1, 0], [1, 0, 1], [0, 0, 0]],), [[1, 0, 0], [0, 1, 0], [1, 1, 1]]), (([[1, 1, 0, 0], [1, 0, 0, 1], [0, 1, 1, 1], [1, 0, 1, 0]],), [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 0, 1], [1, 0, 1, 0]]), (([[1]],), [[0]]), (([[0]],), [[1]])]),
        T("toeplitz", is_toeplitz, [(([[1, 2, 3, 4], [5, 1, 2, 3], [9, 5, 1, 2]],), True), (([[1, 2], [2, 2]],), False), (([[1, 2, 3]],), True), (([[1], [2]],), True), (([[1, 2, 3], [4, 1, 9]],), False), (([[1, 2, 3], [4, 1, 2], [5, 4, 1], [6, 5, 4]],), True)]),
        T("search_matrix_ii", search_matrix_ii, [((_LC240, 5), True), ((_LC240, 20), False), ((_LC240, 30), True), ((_LC240, 1), True), ((_LC240, 18), True), ((_LC240, 31), False), (([[-5]], -5), True), (([[-5]], 0), False), (([[1, 1]], 2), False)]),
        T("spiral_matrix_ii", generate_matrix, [((3,), [[1, 2, 3], [8, 9, 4], [7, 6, 5]]), ((1,), [[1]]), ((2,), [[1, 2], [4, 3]]), ((4,), [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]])]),
        T("set_zeroes", _inplace(set_zeroes), [(([[1, 1, 1], [1, 0, 1], [1, 1, 1]],), [[1, 0, 1], [0, 0, 0], [1, 0, 1]]), (([[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]],), [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]), (([[1, 2], [3, 4]],), [[1, 2], [3, 4]]), (([[0]],), [[0]]), (([[1, 0]],), [[0, 0]]), (([[1], [0], [3]],), [[0], [0], [0]]), (([[1, 2, 3], [4, 0, 6], [7, 8, 0]],), [[1, 0, 0], [0, 0, 0], [0, 0, 0]])]),
        T("diagonal_traverse", find_diagonal_order, [(([[1, 2, 3], [4, 5, 6], [7, 8, 9]],), [1, 2, 4, 7, 5, 3, 6, 8, 9]), (([[1, 2], [3, 4]],), [1, 2, 3, 4]), (([[1, 2, 3]],), [1, 2, 3]), (([[1], [2], [3]],), [1, 2, 3]), (([[1, 2, 3, 4], [5, 6, 7, 8]],), [1, 2, 5, 6, 3, 4, 7, 8]), (([[1, 2], [3, 4], [5, 6]],), [1, 2, 3, 5, 4, 6])]),
        T("game_of_life", _inplace(game_of_life), [(([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]],), [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]), (([[1, 1], [1, 0]],), [[1, 1], [1, 1]]), (([[1]],), [[0]]), (([[0, 0, 0], [1, 1, 1], [0, 0, 0]],), [[0, 1, 0], [0, 1, 0], [0, 1, 0]]), (([[1, 1], [1, 1]],), [[1, 1], [1, 1]])]),
        T("kth_smallest_matrix", kth_smallest, [(([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8), 13), (([[-5]], 1), -5), (([[1, 2], [1, 3]], 2), 1), (([[1, 2], [1, 3]], 4), 3), (([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 1), 1), (([[1, 5, 9], [10, 11, 13], [12, 13, 15]], 9), 15), (([[2, 2], [2, 2]], 3), 2)]),
    )
