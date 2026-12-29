"""21 Extra Bit Manipulation  (6 problems)
From a public 150-question interview list: the ones the earlier files did not have.
"""
from harness import run, T


def is_power_of_two(n: int) -> bool:
    """Power of Two — LC 231 · Easy
    Task. Is n a power of two? Do it without a loop.
    Input. `n`, an integer (may be zero or negative).
    Output. `True` or `False`.
    Example. 16 → True
    """
    raise NotImplementedError


def get_sum(a: int, b: int) -> int:
    """Sum of Two Integers — LC 371 · Medium
    Task. Return a + b without using + or -. Values are between -1000 and 1000.
    Input. `a` and `b`, integers (may be negative).
    Output. Their sum.
    Example. 2, 3 → 5
    """
    raise NotImplementedError


def number_of_steps(num: int) -> int:
    """Number of Steps to Reduce a Number to Zero — LC 1342 · Easy
    Task. If even, halve it; if odd, subtract 1. Return the number of steps to reach 0.
    Input. `num`, an integer, 0 or more.
    Output. An integer: the number of steps.
    Example. 14 → 6
    """
    raise NotImplementedError


def is_sparse(n: int) -> bool:
    """Sparse Number · Easy
    Task. A number is sparse if its binary form has no two neighbouring 1s. Is n sparse?
    Input. `n`, an integer, 0 or more.
    Output. `True` or `False`.
    Example. 5 (101) → True
    """
    raise NotImplementedError


def swap_odd_even_bits(n: int) -> int:
    """Swap Odd and Even Bits · Easy
    Task. Swap bit 0 with bit 1, bit 2 with bit 3, and so on (32-bit, non-negative). Return the
        result.
    Input. `n`, an integer, 0 or more.
    Output. An integer.
    Example. 23 (10111) → 43 (101011)
    """
    raise NotImplementedError


def is_power_of_four(n: int) -> bool:
    """Power of Four — LC 342 · Easy
    Task. Is n a power of four?
    Input. `n`, an integer (may be zero or negative).
    Output. `True` or `False`.
    Example. 16 → True
    """
    raise NotImplementedError


# ---------------------------------------------------------------- tests (the expected answers are written out, so nothing here solves a problem)
if __name__ == "__main__":
    run(
        T("is_power_of_two", is_power_of_two, [
            ((1,), True),
            ((16,), True),
            ((3,), False),
            ((0,), False),
            ((-8,), False),
            ((57,), False),
            ((1048576,), True),
            ((67108864,), True),
            ((2048,), True),
            ((536870912,), True),
            ((24,), False),
            ((8192,), True),
            ((262,), False),
            ((2,), True),
            ((1073741824,), True),
            ((279,), False),
            ((2,), True),
            ((48,), False),
            ((8192,), True),
            ((262144,), True),
            ((8,), True),
            ((2048,), True),
            ((262144,), True),
            ((252,), False),
            ((140,), False),
            ((212,), False),
            ((512,), True),
            ((4194304,), True),
            ((133,), False),
            ((155,), False),
            ((512,), True),
            ((242,), False),
            ((32,), True),
            ((230,), False),
            ((19,), False)]),
        T("get_sum", get_sum, [
            ((1, 2), 3),
            ((2, 3), 5),
            ((-1, 1), 0),
            ((-7, -8), -15),
            ((-337, 941), 604),
            ((-692, -192), -884),
            ((333, -902), -569),
            ((-852, 681), -171),
            ((97, -808), -711),
            ((-252, 193), -59),
            ((-882, 863), -19),
            ((39, -561), -522),
            ((-924, -824), -1748),
            ((-112, -144), -256),
            ((-857, -508), -1365),
            ((-815, 128), -687),
            ((-131, -879), -1010),
            ((693, 158), 851),
            ((-747, 940), 193),
            ((-543, 291), -252),
            ((284, 193), 477),
            ((940, -874), 66),
            ((181, 199), 380),
            ((-188, -899), -1087),
            ((999, -548), 451),
            ((-905, 140), -765),
            ((758, -728), 30),
            ((-407, -142), -549),
            ((-705, 107), -598),
            ((-759, 169), -590),
            ((-369, 147), -222),
            ((671, 396), 1067),
            ((-630, -789), -1419),
            ((191, 169), 360)]),
        T("number_of_steps", number_of_steps, [
            ((14,), 6),
            ((8,), 4),
            ((123,), 12),
            ((0,), 0),
            ((339563,), 29),
            ((993908,), 30),
            ((158176,), 25),
            ((414002,), 26),
            ((682554,), 29),
            ((50631,), 24),
            ((75954,), 23),
            ((861168,), 29),
            ((561913,), 29),
            ((98702,), 23),
            ((383452,), 30),
            ((611097,), 28),
            ((60816,), 23),
            ((953893,), 29),
            ((532084,), 28),
            ((225127,), 30),
            ((39317,), 23),
            ((90122,), 21),
            ((454710,), 28),
            ((438485,), 28),
            ((73248,), 22),
            ((252353,), 27),
            ((95119,), 27),
            ((577814,), 27),
            ((445140,), 28),
            ((61981,), 24),
            ((867017,), 30),
            ((592921,), 26),
            ((129815,), 28),
            ((993473,), 28)]),
        T("is_sparse", is_sparse, [
            ((2,), True),
            ((3,), False),
            ((5,), True),
            ((0,), True),
            ((165,), True),
            ((485,), False),
            ((77,), False),
            ((202,), False),
            ((333,), False),
            ((24,), False),
            ((37,), True),
            ((420,), False),
            ((274,), True),
            ((48,), False),
            ((187,), False),
            ((298,), True),
            ((29,), False),
            ((465,), False),
            ((259,), False),
            ((109,), False),
            ((19,), False),
            ((44,), False),
            ((222,), False),
            ((214,), False),
            ((35,), False),
            ((123,), False),
            ((46,), False),
            ((282,), False),
            ((217,), False),
            ((30,), False),
            ((423,), False),
            ((289,), True),
            ((63,), False),
            ((485,), False)]),
        T("swap_odd_even_bits", swap_odd_even_bits, [
            ((23,), 43),
            ((2,), 1),
            ((0,), 0),
            ((10,), 5),
            ((695425564,), 380871980),
            ((323946139,), 596576615),
            ((847876999,), 826696523),
            ((103694312,), 152911828),
            ((155555737,), 109734758),
            ((202142728,), 202160132),
            ((785310972,), 500029692),
            ((124551738,), 194789685),
            ((461060838,), 666318297),
            ((80521324,), 147608732),
            ((184570285,), 117482078),
            ((931247021,), 994210654),
            ((898017869,), 977884558),
            ((150013383,), 82971339),
            ((516819858,), 768411489),
            ((194804716,), 124565468),
            ((911648019,), 967399971),
            ((126938843,), 190897639),
            ((265862673,), 266632482),
            ((479402028,), 744694812),
            ((132847736,), 198649012),
            ((851864842,), 835296773),
            ((106492238,), 161804941),
            ((474769608,), 747410628),
            ((100035544,), 184129508),
            ((285990742,), 570945449),
            ((621931211,), 438490567),
            ((900094241,), 978953746),
            ((309785426,), 565834657),
            ((252956896,), 254009552)]),
        T("is_power_of_four", is_power_of_four, [
            ((16,), True),
            ((5,), False),
            ((1,), True),
            ((8,), False),
            ((0,), False),
            ((1073741824,), True),
            ((100,), False),
            ((64,), True),
            ((2,), False),
            ((67108864,), True),
            ((100,), False),
            ((23,), False),
            ((262144,), True),
            ((0,), False),
            ((256,), True),
            ((34,), False),
            ((69,), False),
            ((7,), False),
            ((2,), False),
            ((82,), False),
            ((16777216,), True),
            ((268435456,), True),
            ((1024,), True),
            ((33,), False),
            ((38,), False),
            ((268435456,), True),
            ((64,), True),
            ((16,), True),
            ((4,), True),
            ((1024,), True),
            ((262144,), True),
            ((67108864,), True),
            ((1073741824,), True),
            ((8388608,), False),
            ((512,), False)]),
    )
