"""23 Extra Greedy  (13 problems)
From a public 150-question interview list: the ones the earlier files did not have.
"""
from typing import List
from harness import run, T


def activity_selection(start: List[int], end: List[int]) -> int:
    """Activity Selection · Medium
    Task. One person, one activity at a time. An activity can begin only after the previous one has
        ended (next start > previous end). Return the most activities possible.
    Input. `start` and `end`, lists where position i is activity i's start and end time.
    Output. An integer: the number of activities.
    Example. start [1,3,0,5,8,5], end [2,4,6,7,9,9] → 4
    """
    raise NotImplementedError


def job_scheduling(deadlines: List[int], profits: List[int]) -> List[int]:
    """Job Sequencing With Deadlines · Medium
    Task. Each job takes one time unit and earns its profit only if finished by its deadline. All
        profits are different. Return [jobs done, total profit] for the largest profit.
    Input. `deadlines` and `profits`, lists where position i describes job i. A deadline of 2 means
        the job must run in time slot 1 or 2.
    Output. A list of two integers, `[jobs_done, total_profit]`.
    Example. deadlines [4,1,1,1], profits [20,10,40,30] → [2,60]
    """
    raise NotImplementedError


def fractional_knapsack(values: List[int], weights: List[int], capacity: int) -> float:
    """Fractional Knapsack · Medium
    Task. You may take any fraction of an item. Return the largest total value that fits, rounded to
        2 decimals.
    Input. `values` and `weights`, lists where position i describes item i; `capacity`, the most
        weight you can carry.
    Output. A number rounded to 2 decimals.
    Example. values [60,100,120], weights [10,20,30], capacity 50 → 240.0
    """
    raise NotImplementedError


def minimum_platforms(arrivals: List[int], departures: List[int]) -> int:
    """Minimum Number of Platforms · Medium
    Task. Train i is at the station from arrivals[i] to departures[i], both ends included. Return
        the fewest platforms so no two trains share one.
    Input. `arrivals` and `departures`, lists of times (900 means 9:00) where position i is train i.
    Output. An integer: the number of platforms.
    Example. [900,940,950,1100,1500,1800], [910,1200,1120,1130,1900,2000] → 3
    """
    raise NotImplementedError


def huffman_cost(freqs: List[int]) -> int:
    """Huffman Coding Length · Medium
    Task. Each symbol appears freqs[i] times. With the best prefix-free binary code, return the
        total number of bits needed (sum of frequency x code length). One symbol alone needs 0.
    Input. `freqs`, a list of how often each symbol appears.
    Output. An integer: the total bits.
    Example. [5,9,12,13,16,45] → 224
    """
    raise NotImplementedError


def connect_ropes(ropes: List[int]) -> int:
    """Minimum Cost to Connect Ropes · Medium
    Task. Joining two ropes costs the sum of their lengths. Return the smallest total cost to make
        one rope.
    Input. `ropes`, a list of rope lengths.
    Output. An integer: the total cost (0 for a single rope).
    Example. [4,3,2,6] → 29
    """
    raise NotImplementedError


def candy(ratings: List[int]) -> int:
    """Candy — LC 135 · Hard
    Task. Every child gets at least one candy, and a child rated higher than a neighbour gets more
        than that neighbour. Return the fewest candies.
    Input. `ratings`, a list with one rating per child, in line order.
    Output. An integer: the number of candies.
    Example. [1,0,2] → 5
    """
    raise NotImplementedError


def can_complete_circuit(gas: List[int], cost: List[int]) -> int:
    """Gas Station — LC 134 · Medium
    Task. Stations sit on a circle. Station i gives gas[i]; driving to the next costs cost[i].
        Return the start index that completes the loop with an empty tank, or -1. If it exists it is
        unique.
    Input. `gas` and `cost`, lists where position i belongs to station i.
    Output. A station index (counting from 0), or `-1`.
    Example. [1,2,3,4,5], [3,4,5,1,2] → 3
    """
    raise NotImplementedError


def lemonade_change(bills: List[int]) -> bool:
    """Lemonade Change — LC 860 · Easy
    Task. Lemonade costs 5. Customers pay 5, 10 or 20 in order and you start with no money. Can you
        give everyone correct change?
    Input. `bills`, a list of 5s, 10s and 20s in the order customers pay.
    Output. `True` or `False`.
    Example. [5,5,5,10,20] → True
    """
    raise NotImplementedError


def find_content_children(g: List[int], s: List[int]) -> int:
    """Assign Cookies — LC 455 · Easy
    Task. Child i is content with a cookie of size >= g[i]. Each child gets at most one cookie.
        Return the most children you can content.
    Input. `g`, the size each child needs; `s`, the sizes of the cookies.
    Output. An integer: the number of content children.
    Example. [1,2,3], [1,1] → 1
    """
    raise NotImplementedError


def maximum_units(box_types: List[List[int]], truck_size: int) -> int:
    """Maximum Units on a Truck — LC 1710 · Easy
    Task. box_types[i] = [number of boxes, units per box]. The truck holds truck_size boxes. Return
        the most units.
    Input. `box_types`, a list of `[number_of_boxes, units_per_box]`; `truck_size`, the most boxes
        the truck holds.
    Output. An integer: the total units.
    Example. [[1,3],[2,2],[3,1]], 4 → 8
    """
    raise NotImplementedError


def min_add_to_make_valid(s: str) -> int:
    """Minimum Add to Make Parentheses Valid — LC 921 · Medium
    Task. Return the fewest brackets you must insert to make s balanced.
    Input. `s`, a string of `(` and `)`.
    Output. An integer: how many brackets to add.
    Example. '())' → 1
    """
    raise NotImplementedError


def partition_labels(s: str) -> List[int]:
    """Partition Labels — LC 763 · Medium
    Task. Cut s into as many pieces as possible so that each letter appears in only one piece.
        Return the piece lengths.
    Input. `s`, a string of lowercase letters.
    Output. A list of integers: the length of each piece, in order.
    Example. 'ababcbacadefegdehijhklij' → [9,7,8]
    """
    raise NotImplementedError


# ---------------------------------------------------------------- tests (the expected answers are written out, so nothing here solves a problem)
def _close(a, b):
    return abs(a - b) < 0.01


if __name__ == "__main__":
    run(
        T("activity_selection", activity_selection, [
            (([1, 3, 0, 5, 8, 5], [2, 4, 6, 7, 9, 9]), 4),
            (([1, 2], [2, 3]), 1),
            (([10, 12, 20], [20, 25, 30]), 1),
            (([4, 12, 1], [4, 16, 1]), 3),
            (([1, 6, 1], [1, 9, 4]), 2),
            (([7], [7]), 1),
            (([13, 1, 3, 7, 1], [17, 5, 6, 7, 2]), 4),
            (([4], [6]), 1),
            (([4, 3, 9, 5], [4, 7, 13, 10]), 2),
            (([11, 3], [15, 8]), 2),
            (([1], [5]), 1),
            (([15, 13], [17, 16]), 1),
            (([14, 11, 9, 7, 5], [19, 12, 9, 11, 7]), 4),
            (([15, 10, 14, 9, 2], [15, 14, 17, 10, 4]), 3),
            (([15, 13], [15, 18]), 1),
            (([10], [12]), 1),
            (([11, 15, 14, 2, 2, 8], [14, 20, 19, 2, 2, 13]), 3),
            (([9, 14, 9, 12, 11, 0], [12, 16, 10, 16, 11, 3]), 4),
            (([6], [8]), 1),
            (([7, 12], [10, 15]), 2),
            (([5], [8]), 1),
            (([8, 4, 13, 8], [13, 7, 15, 13]), 2),
            (([7, 4, 2, 5], [8, 5, 7, 6]), 2),
            (([15], [19]), 1),
            (([8, 9], [8, 10]), 2),
            (([11, 10, 4, 1], [14, 15, 8, 4]), 2),
            (([12, 12, 3, 15], [17, 15, 3, 16]), 2),
            (([6], [9]), 1),
            (([3, 10], [7, 10]), 2),
            (([0], [4]), 1),
            (([3, 11], [7, 11]), 2),
            (([6], [10]), 1),
            (([4, 8, 11, 11], [7, 8, 11, 14]), 3)]),
        T("job_scheduling", job_scheduling, [
            (([4, 1, 1, 1], [20, 10, 40, 30]), [2, 60]),
            (([2, 1, 2, 1, 1], [100, 19, 27, 25, 15]), [2, 127]),
            (([2, 4, 1], [5, 53, 35]), [3, 93]),
            (([3], [38]), [1, 38]),
            (([2], [3]), [1, 3]),
            (([4], [27]), [1, 27]),
            (([2], [6]), [1, 6]),
            (([4, 1, 1, 2, 1], [37, 38, 26, 4, 15]), [3, 79]),
            (([2], [19]), [1, 19]),
            (([2, 1, 3, 2], [7, 38, 37, 41]), [3, 116]),
            (([3, 1], [36, 46]), [2, 82]),
            (([1], [40]), [1, 40]),
            (([4, 4], [50, 21]), [2, 71]),
            (([4, 3, 3, 2], [51, 12, 45, 50]), [4, 158]),
            (([1, 3], [34, 32]), [2, 66]),
            (([4, 3, 1], [8, 33, 27]), [3, 68]),
            (([3, 2], [32, 27]), [2, 59]),
            (([1], [49]), [1, 49]),
            (([3, 3, 3, 4, 4], [5, 54, 6, 18, 31]), [4, 109]),
            (([1, 1, 3, 4, 3, 4], [57, 43, 23, 2, 30, 59]), [4, 169]),
            (([1, 4], [4, 14]), [2, 18]),
            (([3, 2, 2, 4, 4, 4, 1], [11, 29, 26, 36, 18, 9, 53]), [4, 136]),
            (([3, 4, 3, 4], [15, 10, 6, 12]), [4, 43]),
            (([2, 2], [1, 32]), [2, 33]),
            (([2, 3, 3, 1, 2, 4, 3], [40, 37, 21, 9, 45, 33, 59]), [4, 177]),
            (([1, 4, 4, 4, 4, 4], [7, 31, 41, 26, 4, 13]), [4, 111]),
            (([2], [29]), [1, 29]),
            (([1, 3], [39, 4]), [2, 43]),
            (([1], [37]), [1, 37]),
            (([1, 3], [40, 2]), [2, 42]),
            (([2], [40]), [1, 40]),
            (([2, 3, 3, 3], [31, 8, 55, 32]), [3, 118])]),
        T("fractional_knapsack", fractional_knapsack, [
            (([60, 100, 120], [10, 20, 30], 50), 240.0),
            (([500], [30], 10), 166.67),
            (([1], [1], 0), 0.0),
            (([10, 26, 42], [2, 3, 18], 6), 38.33),
            (([38, 4, 33], [7, 2, 3], 27), 75.0),
            (([5, 16, 6, 36], [14, 2, 19, 4], 14), 54.86),
            (([41, 38, 4, 37, 38, 26], [2, 8, 2, 18, 5, 10], 26), 145.06),
            (([35, 8], [19, 10], 35), 43.0),
            (([12, 7, 38, 37, 41, 13], [12, 4, 18, 3, 19, 2], 39), 122.67),
            (([32, 44], [18, 14], 20), 54.67),
            (([38, 30, 24, 20], [8, 6, 8, 3], 36), 112.0),
            (([34, 32, 22], [15, 10, 20], 4), 12.8),
            (([33], [14], 10), 23.57),
            (([10, 32, 27], [2, 3, 18], 36), 69.0),
            (([22, 45, 23], [20, 16, 19], 29), 60.74),
            (([6], [9], 30), 6.0),
            (([43, 5, 4, 47, 45, 20], [19, 15, 10, 13, 12, 1], 29), 118.79),
            (([11, 40, 8], [16, 2, 7], 18), 54.19),
            (([48, 16], [13, 13], 31), 64.0),
            (([11], [15], 25), 11.0),
            (([18, 9, 28, 36, 18], [14, 12, 13, 8, 5], 5), 22.5),
            (([10, 15], [8, 1], 31), 25.0),
            (([12, 17, 19, 1, 10], [14, 18, 12, 20, 19], 20), 26.56),
            (([45, 33], [20, 2], 29), 78.0),
            (([36, 26, 26, 26, 26, 7], [16, 13, 2, 7, 3, 7], 28), 114.0),
            (([8, 22], [20, 2], 6), 23.6),
            (([37], [5], 34), 37.0),
            (([24], [20], 1), 1.2),
            (([14], [20], 24), 14.0),
            (([41, 17], [12, 20], 23), 50.35),
            (([8, 8, 32, 30], [16, 16, 10, 3], 9), 49.2),
            (([48], [11], 16), 48.0),
            (([45, 11, 34, 2], [7, 17, 12, 5], 34), 88.71)], cmp=_close),
        T("minimum_platforms", minimum_platforms, [
            (([900, 940, 950, 1100, 1500, 1800], [910, 1200, 1120, 1130, 1900, 2000]), 3),
            (([1, 5], [5, 9]), 2),
            (([1], [2]), 1),
            (([4, 12, 20, 1, 2, 17], [4, 14, 24, 1, 6, 18]), 2),
            (([2], [5]), 1),
            (([2, 7, 2, 17, 13, 1, 18], [2, 8, 7, 22, 17, 1, 22]), 2),
            (([1, 7, 1, 17, 4, 9, 13], [2, 11, 1, 21, 6, 13, 19]), 2),
            (([3, 18, 18], [8, 19, 20]), 2),
            (([17, 2], [21, 2]), 1),
            (([15, 17, 13, 10], [18, 21, 16, 12]), 2),
            (([7, 5, 7, 2, 18], [9, 9, 10, 4, 23]), 3),
            (([9, 19, 2, 3, 16, 13, 5, 10], [10, 22, 5, 3, 21, 13, 11, 14]), 3),
            (([10, 11, 19, 15, 18, 14], [10, 17, 19, 17, 21, 19]), 3),
            (([1, 9], [6, 13]), 1),
            (([9, 12, 11, 0, 14, 11, 5, 19], [9, 15, 11, 1, 20, 13, 6, 24]), 2),
            (([12, 12, 15, 2], [13, 15, 18, 6]), 2),
            (([4, 13, 17, 8, 13], [6, 18, 20, 9, 14]), 2),
            (([5, 4], [6, 9]), 2),
            (([0, 15, 18, 5], [2, 17, 18, 6]), 1),
            (([17, 11, 19, 18, 10, 4, 16], [21, 16, 24, 23, 10, 7, 22]), 4),
            (([12, 12, 12, 3, 15, 20, 12], [12, 13, 12, 4, 18, 21, 12]), 4),
            (([19, 1, 3, 0, 18, 4], [23, 1, 5, 4, 18, 4]), 3),
            (([19, 12, 4, 20], [21, 14, 8, 22]), 2),
            (([3, 3, 15, 14, 15, 15, 9, 2], [4, 3, 20, 16, 20, 17, 12, 8]), 4),
            (([16, 0, 6], [20, 2, 7]), 1),
            (([16], [18]), 1),
            (([8, 16], [10, 17]), 1),
            (([7, 17, 17, 16, 10, 20], [8, 21, 23, 22, 16, 26]), 4),
            (([7, 12, 7, 6], [11, 15, 9, 11]), 3),
            (([0], [6]), 1),
            (([15, 8, 6, 19, 11], [18, 14, 11, 21, 13]), 3),
            (([7, 3], [8, 6]), 1),
            (([10, 6, 15, 19], [14, 12, 15, 22]), 2)]),
        T("huffman_cost", huffman_cost, [
            (([5, 9, 12, 13, 16, 45],), 224),
            (([7],), 0),
            (([1, 1],), 2),
            (([5, 13, 21],), 57),
            (([3],), 0),
            (([4, 12, 19, 2, 30],), 128),
            (([7, 2, 3, 14, 14],), 83),
            (([8],), 0),
            (([18],), 0),
            (([2, 27, 19, 4],), 83),
            (([21, 21],), 42),
            (([2, 19, 19, 13, 2],), 112),
            (([2, 18],), 20),
            (([10, 14],), 24),
            (([18, 4],), 22),
            (([10, 18, 27, 22, 6],), 182),
            (([19],), 0),
            (([21, 7, 12, 4, 18],), 135),
            (([3, 19, 2, 20, 7, 16],), 151),
            (([18, 14, 25, 11, 15, 19],), 262),
            (([12, 10, 8, 26],), 104),
            (([23, 25],), 48),
            (([3, 19],), 22),
            (([17, 16, 29],), 95),
            (([24, 15, 10],), 74),
            (([3, 4, 17, 14, 6],), 91),
            (([5, 30, 16],), 72),
            (([2, 22, 3, 25],), 84),
            (([19, 26, 29, 27, 11],), 254),
            (([23, 12, 20],), 87),
            (([19, 26, 15, 3],), 118),
            (([9],), 0),
            (([23, 22, 3, 2],), 82)]),
        T("connect_ropes", connect_ropes, [
            (([4, 3, 2, 6],), 29),
            (([1, 2, 3],), 9),
            (([5],), 0),
            (([5, 13, 21],), 57),
            (([3],), 0),
            (([4, 12, 19, 2, 30],), 128),
            (([7, 2, 3, 14, 14],), 83),
            (([8],), 0),
            (([18],), 0),
            (([2, 27, 19, 4],), 83),
            (([21, 21],), 42),
            (([2, 19, 19, 13, 2],), 112),
            (([2, 18],), 20),
            (([10, 14],), 24),
            (([18, 4],), 22),
            (([10, 18, 27, 22, 6],), 182),
            (([19],), 0),
            (([21, 7, 12, 4, 18],), 135),
            (([3, 19, 2, 20, 7, 16],), 151),
            (([18, 14, 25, 11, 15, 19],), 262),
            (([12, 10, 8, 26],), 104),
            (([23, 25],), 48),
            (([3, 19],), 22),
            (([17, 16, 29],), 95),
            (([24, 15, 10],), 74),
            (([3, 4, 17, 14, 6],), 91),
            (([5, 30, 16],), 72),
            (([2, 22, 3, 25],), 84),
            (([19, 26, 29, 27, 11],), 254),
            (([23, 12, 20],), 87),
            (([19, 26, 15, 3],), 118),
            (([9],), 0),
            (([23, 22, 3, 2],), 82)]),
        T("candy", candy, [
            (([1, 0, 2],), 5),
            (([1, 2, 2],), 4),
            (([1, 3, 4, 5, 2],), 11),
            (([1, 3, 5, 0, 0, 4],), 10),
            (([2, 4],), 3),
            (([4],), 1),
            (([0, 0, 3, 3],), 5),
            (([1, 0],), 3),
            (([3, 0, 4, 0, 1, 5, 5, 4, 0],), 17),
            (([0, 1, 0, 4, 1, 2, 3],), 12),
            (([4, 0, 4],), 5),
            (([4, 5, 1, 0, 4],), 9),
            (([2, 0, 4, 5],), 8),
            (([4, 0],), 3),
            (([3, 5, 4, 3],), 7),
            (([3, 4, 3, 2, 2, 1],), 10),
            (([5, 1, 0],), 6),
            (([4, 3, 2, 5, 3],), 9),
            (([4, 0, 0, 4, 3],), 7),
            (([2, 1, 3],), 5),
            (([0, 5, 0, 4, 4, 2, 2],), 10),
            (([4, 3, 4, 3, 0, 0],), 10),
            (([3, 5, 5, 0, 0],), 7),
            (([5, 4, 5, 3, 2],), 9),
            (([5, 2, 0, 3, 2, 1, 4],), 14),
            (([3, 0],), 3),
            (([2, 1, 5, 1],), 6),
            (([3, 3, 0, 1, 3, 3, 4],), 12),
            (([1, 3, 4, 2, 5],), 9),
            (([2, 5, 3, 1, 1, 0, 1],), 12),
            (([1, 5, 1],), 4),
            (([3],), 1),
            (([2, 2, 0],), 4)]),
        T("can_complete_circuit", can_complete_circuit, [
            (([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3),
            (([2, 3, 4], [3, 4, 3]), -1),
            (([5], [4]), 0),
            (([3, 5, 0], [6, 4, 0]), -1),
            (([4, 1, 0], [3, 3, 0]), -1),
            (([4, 3], [6, 4]), -1),
            (([5], [4]), 0),
            (([4, 1, 3, 5, 4], [6, 2, 3, 4, 3]), -1),
            (([3, 3, 0], [6, 4, 4]), -1),
            (([5, 2, 4], [4, 6, 3]), -1),
            (([2], [5]), -1),
            (([1, 4, 0, 3], [1, 6, 2, 1]), -1),
            (([3, 3, 6, 3, 0, 1], [3, 4, 2, 1, 6, 3]), -1),
            (([1, 5, 6, 4, 4], [3, 6, 6, 6, 5]), -1),
            (([4, 0, 2, 4, 0], [6, 1, 4, 3, 1]), -1),
            (([2, 4, 2, 3, 0, 0], [3, 3, 3, 2, 0, 1]), -1),
            (([5], [3]), 0),
            (([4, 0, 1, 4, 2, 1], [6, 4, 2, 5, 6, 0]), -1),
            (([4, 2, 1, 2, 6, 1], [5, 1, 4, 6, 6, 6]), -1),
            (([6, 3], [1, 4]), 0),
            (([5, 0, 0, 6], [3, 2, 1, 5]), 3),
            (([3, 4, 4], [3, 5, 2]), 2),
            (([3], [5]), -1),
            (([1], [0]), 0),
            (([6, 5], [4, 6]), 0),
            (([5, 2, 1, 4, 4], [0, 0, 6, 5, 5]), 0),
            (([3], [6]), -1),
            (([2, 1], [4, 1]), -1),
            (([2, 4, 3, 6, 1], [5, 2, 3, 5, 4]), -1),
            (([6, 4, 1, 4, 1], [6, 3, 6, 1, 4]), -1),
            (([1], [3]), -1),
            (([4, 0, 2, 5, 4], [6, 6, 0, 4, 0]), -1),
            (([2, 0], [4, 3]), -1)]),
        T("lemonade_change", lemonade_change, [
            (([5, 5, 5, 10, 20],), True),
            (([5, 5, 10, 10, 20],), False),
            (([10],), False),
            (([5, 10, 5, 5, 20, 5],), True),
            (([20, 5, 20, 5, 5, 5],), False),
            (([10, 5, 5, 5, 20, 10, 5],), False),
            (([5, 20],), False),
            (([20],), False),
            (([5, 5, 5, 20, 5, 5, 10],), True),
            (([20, 5, 20],), False),
            (([20, 5, 5, 20, 20],), False),
            (([5, 5, 20, 5],), False),
            (([20],), False),
            (([10, 20, 10, 5],), False),
            (([20, 10, 5, 5, 5, 5, 5, 5],), False),
            (([20, 10, 5, 10, 5],), False),
            (([5, 20],), False),
            (([5, 5, 5, 10, 10, 5, 5],), True),
            (([20, 5, 5, 5, 20, 10, 20, 10, 5],), False),
            (([5, 10],), True),
            (([5, 5],), True),
            (([5, 10, 5, 5, 10, 5, 5, 20],), True),
            (([10, 5],), False),
            (([5, 5, 5, 10],), True),
            (([10, 5, 5, 10, 10, 20, 5],), False),
            (([10, 20, 5],), False),
            (([5, 10, 5, 5, 5, 5, 5],), True),
            (([5, 5, 10, 20],), True),
            (([5, 5, 5],), True),
            (([10, 20, 5],), False),
            (([5, 20, 20, 5, 10, 20],), False),
            (([10, 10, 10, 5, 10, 10, 5],), False),
            (([5, 5, 10, 5],), True)]),
        T("find_content_children", find_content_children, [
            (([1, 2, 3], [1, 1]), 1),
            (([1, 2], [1, 2, 3]), 2),
            (([2], []), 0),
            (([3, 7, 1, 2, 9, 2], [1, 9, 4, 1, 2]), 4),
            (([7, 2, 4, 2, 9, 7, 1], [4]), 1),
            (([7], []), 0),
            (([1, 9, 3, 5], [3, 9, 2, 5, 9, 3]), 4),
            (([4, 6], [9]), 1),
            (([1, 4], [9, 7, 6, 8, 8, 6, 5]), 2),
            (([3, 4, 2, 5], [8, 6, 8, 5, 2, 2, 9, 7]), 4),
            (([6, 3, 8], [1, 2, 9, 6, 6, 6]), 3),
            (([8, 2, 2, 5, 8, 2, 1, 5], [5, 7, 6, 1, 8, 6, 3]), 6),
            (([8, 1], [5, 3, 4]), 1),
            (([7, 8, 2, 3, 8, 7, 9], [3, 7, 9, 5]), 4),
            (([6, 7, 4, 3, 2, 3, 3], [4, 1, 8]), 1),
            (([5, 5, 1], [7, 9]), 1),
            (([6, 3, 9, 1, 8, 9], [7, 7, 7, 2, 8, 7]), 4),
            (([4], [4]), 1),
            (([3, 2, 6, 1, 2, 1, 3, 9], [6]), 0),
            (([2], [7, 3, 5]), 1),
            (([6, 8, 2, 2, 8, 8], [8, 5, 2, 3, 2, 6, 5]), 3),
            (([3, 9, 1, 4, 9, 6, 3, 9], []), 0),
            (([2, 5, 9, 6, 3], [4, 9, 9, 9, 6]), 5),
            (([4, 4, 7, 4], [9, 8, 6]), 3),
            (([1], [8, 5, 4, 6]), 1),
            (([6, 6, 2, 4, 2, 4, 8, 4], [4, 8, 1, 8, 6]), 2),
            (([2, 7], [8, 3, 7]), 2),
            (([2, 7, 8, 7, 2, 3], [3, 1]), 0),
            (([8, 3, 8], [3, 9, 9, 3, 1]), 3),
            (([2], [3, 7, 4, 4, 1, 5, 4, 5]), 1),
            (([6, 5, 9, 7], [1, 6]), 1),
            (([9, 7, 9, 3, 9, 3, 9, 9], []), 0),
            (([3, 1, 3, 3, 3, 8, 2, 9], []), 0)]),
        T("maximum_units", maximum_units, [
            (([[1, 3], [2, 2], [3, 1]], 4), 8),
            (([[5, 10], [2, 5], [4, 7], [3, 9]], 10), 91),
            (([[2, 7], [1, 2], [5, 2]], 6), 22),
            (([[5, 4]], 1), 4),
            (([[4, 7]], 2), 14),
            (([[1, 9], [4, 1]], 10), 13),
            (([[2, 1]], 10), 2),
            (([[1, 4], [1, 9], [2, 5], [4, 3]], 9), 35),
            (([[5, 5]], 9), 25),
            (([[1, 4], [3, 2]], 9), 10),
            (([[5, 1]], 10), 5),
            (([[4, 9], [4, 6]], 8), 60),
            (([[3, 5], [2, 3], [2, 2], [5, 5]], 9), 43),
            (([[3, 8], [3, 2], [1, 9], [4, 3]], 6), 39),
            (([[4, 7], [1, 2]], 9), 30),
            (([[3, 6], [5, 8], [5, 8]], 2), 16),
            (([[3, 8]], 12), 24),
            (([[1, 5]], 11), 5),
            (([[3, 7], [3, 1], [4, 6], [2, 2]], 8), 47),
            (([[2, 5]], 3), 10),
            (([[4, 7], [4, 2]], 3), 21),
            (([[4, 9], [3, 3], [4, 9], [3, 7]], 6), 54),
            (([[2, 3], [1, 3], [2, 4], [2, 1]], 8), 19),
            (([[3, 5], [1, 3]], 7), 18),
            (([[5, 6], [2, 9], [5, 1]], 8), 49),
            (([[4, 7], [4, 2], [4, 7], [1, 4]], 2), 14),
            (([[4, 3], [1, 6]], 10), 18),
            (([[1, 1]], 10), 1),
            (([[5, 2], [3, 1]], 2), 4),
            (([[5, 7], [2, 5]], 6), 40),
            (([[4, 2], [1, 8], [4, 8]], 8), 46),
            (([[1, 3], [1, 6], [3, 8]], 12), 33)]),
        T("min_add_to_make_valid", min_add_to_make_valid, [
            (('())',), 1),
            (('(((',), 3),
            (('()))((',), 4),
            (('',), 0),
            (('()(((',), 3),
            (('(((()',), 3),
            (('((()((',), 4),
            (('()(',), 1),
            (('(()',), 1),
            (('(()(((',), 4),
            (('(((()',), 3),
            (('))))))((((',), 10),
            ((')))))(()(',), 7),
            (('())((',), 3),
            ((')))))(()',), 6),
            (('(()))))',), 3),
            (('',), 0),
            ((')(()(()',), 3),
            (('()',), 0),
            ((')(()))',), 2),
            (('))',), 2),
            (('))((((',), 6),
            (('((',), 2),
            (('',), 0),
            (('())(())',), 1),
            ((')(()))))(',), 5),
            ((')(((()(',), 5),
            ((')',), 1),
            (('((((()(((',), 7),
            ((')())))(()',), 5),
            ((')))((()',), 5),
            ((')(((',), 4),
            ((')(()())(',), 2),
            (('()(((',), 3)]),
        T("partition_labels", partition_labels, [
            (('ababcbacadefegdehijhklij',), [9, 7, 8]),
            (('eccbbbbdec',), [10]),
            (('abc',), [1, 1, 1]),
            (('bdaaea',), [1, 1, 4]),
            (('eaebaa',), [6]),
            (('dabaeda',), [7]),
            (('abeaeedaba',), [10]),
            (('bcdbeaece',), [9]),
            (('baeebcaeaea',), [11]),
            (('bdedcdedcc',), [1, 9]),
            (('bbae',), [2, 1, 1]),
            (('edcdc',), [1, 4]),
            (('aaedbcbdda',), [10]),
            (('aeecccededa',), [11]),
            (('cd',), [1, 1]),
            (('aacedcdcadcb',), [11, 1]),
            (('adabcbbddd',), [10]),
            (('bd',), [1, 1]),
            (('ecbdecd',), [7]),
            (('dbbabb',), [1, 5]),
            (('bade',), [1, 1, 1, 1]),
            (('cca',), [2, 1]),
            (('dec',), [1, 1, 1]),
            (('ecbeeadedd',), [10]),
            (('daddaba',), [7]),
            (('dbac',), [1, 1, 1, 1]),
            (('aaaebeacea',), [10]),
            (('be',), [1, 1]),
            (('bccecda',), [1, 4, 1, 1]),
            (('dd',), [2]),
            (('dcabaccd',), [8]),
            (('beabecbeaeca',), [12]),
            (('cecbcbeeecbe',), [12])]),
    )
