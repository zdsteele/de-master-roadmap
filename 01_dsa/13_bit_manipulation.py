"""13 Bit Manipulation  (4 problems)
Theory: & | ^ ~ << >>. x & (x-1) clears the lowest set bit. x ^ x = 0, x ^ 0 = x (XOR cancels
pairs). Python ints are unbounded: mask with 0xFFFFFFFF if you simulate 32-bit behaviour.
bin(x), int(s, 2), divmod loops for other bases.
"""
from typing import List
from harness import T, run


def convert_to_base7(num: int) -> str:
    """Base 7 — LC 504 · Easy
    Task. Write the integer in base 7 (digits 0–6, where each position is worth 7 times the one to
        its right). Negative numbers get a minus sign in front.
    Input. `num` — an integer (can be negative or zero).
    Output. The base-7 representation as a STRING.
    Example. `100` → `"202"` (2·49 + 0·7 + 2). `-7` → `"-10"`. `0` → `"0"`.
    Constraints. −10⁷ ≤ num ≤ 10⁷.
    """
    raise NotImplementedError


def single_number(nums: List[int]) -> int:
    """Single Number — LC 136 · Easy
    Task. Every number in the list appears exactly twice, except one number that appears once. Find
        that single number, using O(n) time and only O(1) extra memory (hint: XOR).
    Input. `nums` — a non-empty list of integers.
    Output. The number that appears only once (an `int`).
    Example. `[4,1,2,1,2]` → `4`.
    """
    raise NotImplementedError


def hamming_weight(n: int) -> int:
    """Number of 1 Bits — LC 191 · Easy
    Task. Count how many bits are 1 when the number is written in binary.
    Input. `n` — a non-negative integer.
    Output. The number of 1 bits (an `int`).
    Example. `11` is `1011` in binary → `3`. `128` is `10000000` → `1`.
    """
    raise NotImplementedError


def add_binary(a: str, b: str) -> str:
    """Add Binary — LC 67 · Easy
    Task. Add two numbers that are written as binary strings, and return the sum as a binary string.
        Try to do it digit by digit with a carry instead of converting with `int(x, 2)`.
    Input. `a`, `b` — two strings made of `0` and `1` (no leading zeros, except the number zero
        itself, `"0"`).
    Output. The sum as a binary STRING.
    Example. `"11"` + `"1"` → `"100"` (3 + 1 = 4). `"1010"` + `"1011"` → `"10101"` (10 + 11 = 21).
    Constraints. lengths up to 10⁴; no leading zeros except `"0"`.
    Edge cases. different lengths; final carry (`"1"+"1"`); `"0"+"0"`.
    """
    raise NotImplementedError


if __name__ == "__main__":
    run(
        T("base_7", convert_to_base7, [((100,),"202"),((-7,),"-10"),((0,),"0"),((7,),"10"),((49,),"100"),((-1,),"-1")]),
        T("single_number", single_number, [(([2,2,1],),1),(([4,1,2,1,2],),4),(([1],),1),(([-1,-1,-2],),-2)]),
        T("number_of_1_bits", hamming_weight, [((11,),3),((128,),1),((2147483645,),30),((0,),0),((255,),8)]),
        T("add_binary", add_binary, [(("11","1"),"100"),(("1010","1011"),"10101"),(("0","0"),"0"),(("1","1"),"10"),(("1111","1"),"10000")]),
    )
