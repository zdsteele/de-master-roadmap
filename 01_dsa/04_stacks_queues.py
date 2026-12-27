"""04 Stacks & Queues  (6 problems)
Theory: stack = LIFO (list append/pop O(1)); queue = FIFO (collections.deque, NOT list.pop(0)).
Monotonic stack: keep indices whose values are sorted; pop while the new element breaks
the order - each element pushed/popped once => O(n).
"""
from typing import List

from harness import T, fuzz, run


def cal_points(operations: List[str]) -> int:
    """Baseball Game — LC 682 · Easy
    Task. You are keeping score in a baseball game. Go through the operations in order. A number (as
        text) is a new score to add. `"+"` = a new score equal to the sum of the previous two
        scores. `"D"` = a new score equal to double the previous score. `"C"` = cancel the previous
        score (remove it as if it never happened). At the end, add up all the scores that remain.
    Input. `operations` — a list of strings, each an integer like `"5"` or `"-2"`, or one of `"+"`,
        `"D"`, `"C"`. They are always valid (for example `"+"` always has two earlier scores).
    Output. The sum of all remaining scores (an `int`).
    Example. `["5","2","C","D","+"]` → `30`. Scores: [5] → [5,2] → `C` removes the 2: [5] → `D` adds
        10: [5,10] → `+` adds 5+10=15: [5,10,15] → sum 30.
    Constraints. 1 ≤ ops ≤ 1000; operations are always valid.
    Edge cases. negatives (`"-2"`); `C` right after the first score.
    """
    raise NotImplementedError


def is_valid(s: str) -> bool:
    """Valid Parentheses — LC 20 · Easy
    Task. The string contains only the bracket characters ( ) [ ] { }. It is valid if every opening
        bracket is closed by the SAME kind of bracket, and the brackets close in the right order
        (the most recently opened one closes first).
    Input. `s` — a string made only of `()[]{}`.
    Output. `True` if the brackets are valid, otherwise `False`.
    Example. `"()[]{}"` → `True`; `"{[]}"` → `True`; `"(]"` → `False` (wrong kind); `"([)]"` →
        `False` (closed in the wrong order).
    Constraints. 1 ≤ len ≤ 10^4.
    Edge cases. a lone closer `")"` (empty stack!); lone opener `"("` (leftover stack); odd length.
    """
    raise NotImplementedError


def eval_rpn(tokens: List[str]) -> int:
    """Evaluate Reverse Polish Notation — LC 150 · Medium
    Task. Evaluate an arithmetic expression written in Reverse Polish Notation (postfix): the
        operator comes AFTER its two numbers. So `["4","13","5","/","+"]` means 4 + (13 / 5).
        Division of integers truncates toward zero (so -0.75 becomes 0 and -3.5 becomes -3).
    Input. `tokens` — a list of strings: integers like `"13"` or `"-4"`, or one of the operators `+
        - * /`. The expression is always valid.
    Output. The value of the expression (an `int`).
    Example. `["4","13","5","/","+"]` → `6` (13/5 = 2, then 4 + 2). `["3","-4","/"]` → `0` (3 / -4 =
        -0.75, truncated to 0).
    Constraints. 1 ≤ tokens ≤ 10^4; valid expression; no division by zero.
    """
    raise NotImplementedError


def daily_temperatures(temperatures: List[int]) -> List[int]:
    """Daily Temperatures — LC 739 · Medium
    Task. For each day, find how many days you have to wait until a WARMER (strictly higher)
        temperature. If no warmer day ever comes, the answer for that day is 0.
    Input. `temperatures` — a list of integers, one temperature per day.
    Output. A new list of the same length; position `i` holds the number of days from day `i` until
        a warmer day, or `0`.
    Example. `[73,74,75,71,69,72,76,73]` → `[1,1,4,2,1,1,0,0]` (day 2 has 75; the next warmer day is
        day 6 with 76, which is 4 days later).
    Constraints. 1 ≤ n ≤ 10^5.
    Target. O(n) amortised (each index pushed/popped once). Brute force is O(n²).
    """
    raise NotImplementedError

    


class MinStack:
    """Min Stack — LC 155 · Medium
    Task. Build a stack (last in, first out) class that can also tell you its smallest value
        instantly. Every method must run in O(1) time. Methods: `push(val)` adds a number on top;
        `pop()` removes the top number (returns nothing); `top()` returns the top number without
        removing it; `get_min()` returns the smallest number currently in the stack.
    Input. Nothing for the class itself. The tests create `MinStack()` and then call the methods in
        order; `push` gets an integer.
    Output. `push` and `pop` return nothing (`None`). `top()` and `get_min()` return an integer. All
        calls must reflect the stack's current contents.
    Example. `push(-2)`, `push(0)`, `push(-3)`, then `get_min()` → `-3`; `pop()`; `top()` → `0`;
        `get_min()` → `-2`.
    Edge cases. duplicate minimums (`push 1, push 1, pop, get_min` → 1: the second push must record
        the min too).
    """

    def __init__(self) -> None:
        raise NotImplementedError

    def push(self, val: int) -> None:

        raise NotImplementedError

    def pop(self) -> None:
        raise NotImplementedError

    def top(self) -> int:
        raise NotImplementedError
    
    def get_min(self) -> int:
        raise NotImplementedError


def largest_rectangle_area(heights: List[int]) -> int:
    """Largest Rectangle in Histogram — LC 84 · Hard
    Task. The list is a histogram: each number is the height of a bar, every bar is 1 wide, and the
        bars touch. Find the area of the biggest rectangle that fits entirely inside the bars (its
        height is limited by the shortest bar it covers).
    Input. `heights` — a list of non-negative integers.
    Output. The largest rectangle area (an `int`).
    Example. `[2,1,5,6,2,3]` → `10` (the two bars of heights 5 and 6 give a rectangle of height 5
        and width 2).
    Constraints. 1 ≤ n ≤ 10^5; 0 ≤ h ≤ 10^4.
    Target. O(n).
    Edge cases. strictly increasing ; all equal; a zero in the middle.
    """
    raise NotImplementedError


def _minstack(ops):
    s, out = MinStack(), []
    for op in ops:
        name, *arg = op
        out.append(getattr(s, name)(*arg))
    return out


# ---- reference solutions + generators for fuzz() (many extra cases, so a solution that only handles the hand-written ones can't pass)
# baseball_game: the scores on the board as a plain list; the generator only uses C / D / + when enough scores exist
def _cp_ref(operations):
    scores = []
    for op in operations:
        if op == "C":
            scores = scores[:-1]
        elif op == "D":
            scores = scores + [2 * scores[-1]]
        elif op == "+":
            scores = scores + [scores[-1] + scores[-2]]
        else:
            scores = scores + [int(op)]
    return sum(scores)
def _cp_gen(rng):
    ops, board = [], 0
    for _ in range(rng.randint(1, 12)):
        op = rng.choice(["num"] + (["C", "D"] if board >= 1 else []) + (["+"] if board >= 2 else []))
        ops.append(str(rng.randint(-30, 30)) if op == "num" else op)
        board += -1 if op == "C" else 1
    return (ops,)

# valid_parentheses: keep deleting matched pairs; valid only if nothing is left
def _par_ref(s):
    while True:
        t = s.replace("()", "").replace("[]", "").replace("{}", "")
        if t == s:
            return s == ""
        s = t
def _par_gen(rng):
    if rng.random() < 0.4:                                             # random brackets: nearly always invalid
        return ("".join(rng.choice("()[]{}") for _ in range(rng.randint(1, 10))),)
    s = ""
    for _ in range(rng.randint(1, 5)):                                 # a valid string: insert matched pairs anywhere
        i = rng.randint(0, len(s))
        s = s[:i] + rng.choice(["()", "[]", "{}"]) + s[i:]
    if rng.random() < 0.5:                                             # ...and half the time change one bracket (a near miss)
        i = rng.randrange(len(s))
        s = s[:i] + rng.choice("()[]{}") + s[i + 1:]
    return (s,)

# eval_rpn: the generator builds an expression tree (so it never divides by zero); the reference reads the tokens from the right, recursively
def _rpn_apply(op, a, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    return int(a / b)                                                  # division truncates toward zero
def _rpn_ref(tokens):
    def ev(i):                                                         # -> (value of the expression ending at tokens[i], index just before where it starts)
        t = tokens[i]
        if t not in ("+", "-", "*", "/"):
            return int(t), i - 1
        right, j = ev(i - 1)
        left, k = ev(j)
        return _rpn_apply(t, left, right), k
    return ev(len(tokens) - 1)[0]
def _rpn_gen(rng):
    def build(depth):
        if depth == 0 or rng.random() < 0.3:
            v = rng.randint(-9, 9)
            return [str(v)], v
        while True:
            lt, lv = build(depth - 1)
            rt, rv = build(depth - 1)
            op = rng.choice("+-*/")
            if op == "/" and rv == 0:
                continue
            return lt + rt + [op], _rpn_apply(op, lv, rv)
    return (build(3)[0],)

# daily_temperatures: for each day, scan forward for a warmer one (a narrow range of values gives plenty of ties)
def _dt_ref(temperatures):
    return [next((j - i for j in range(i + 1, len(temperatures)) if temperatures[j] > temperatures[i]), 0) for i in range(len(temperatures))]
def _dt_gen(rng):
    return ([rng.randint(30, 40) for _ in range(rng.randint(1, 12))],)

# min_stack: a plain list, with min() taken on demand (the generator only pops/peeks a non-empty stack)
def _ms_ref(ops):
    items, out = [], []
    for name, *arg in ops:
        if name == "push":
            items.append(arg[0])
            out.append(None)
        elif name == "pop":
            items.pop()
            out.append(None)
        elif name == "top":
            out.append(items[-1])
        else:
            out.append(min(items))
    return out
def _ms_gen(rng):
    ops, size = [], 0
    for _ in range(rng.randint(2, 14)):
        name = rng.choice(["push", "push", "pop", "top", "get_min"] if size else ["push"])
        ops.append(("push", rng.randint(-5, 5)) if name == "push" else (name,))
        size += 1 if name == "push" else -1 if name == "pop" else 0
    return (ops,)

# largest_rectangle: try every pair of bars as the left and right edge; the height is the shortest bar between them
def _lr_ref(heights):
    return max(min(heights[i:j + 1]) * (j - i + 1) for i in range(len(heights)) for j in range(i, len(heights)))
def _lr_gen(rng):
    return ([rng.randint(0, 7) for _ in range(rng.randint(1, 10))],)


if __name__ == "__main__":
    run(
        T("baseball_game", cal_points, [((["5","2","C","D","+"],),30),((["5","-2","4","C","D","9","+","+"],),27),((["1","C"],),0),((["1"],),1)] + fuzz(_cp_ref, _cp_gen)),
        T("valid_parentheses", is_valid, [(("()",),True),(("()[]{}",),True),(("(]",),False),(("([)]",),False),(("{[]}",),True),(("(",),False),((")",),False),(("((()))",),True)] + fuzz(_par_ref, _par_gen)),
        T("eval_rpn", eval_rpn, [((["2","1","+","3","*"],),9),((["4","13","5","/","+"],),6),((["10","6","9","3","+","-11","*","/","*","17","+","5","+"],),22),((["3","-4","/"],),0),((["-7","2","/"],),-3)] + fuzz(_rpn_ref, _rpn_gen)),
        T("daily_temperatures", daily_temperatures, [(([73,74,75,71,69,72,76,73],),[1,1,4,2,1,1,0,0]),(([30,40,50,60],),[1,1,1,0]),(([30,60,90],),[1,1,0]),(([90,80],),[0,0]),(([50],),[0])] + fuzz(_dt_ref, _dt_gen)),
        T("min_stack", _minstack, [(([("push",-2),("push",0),("push",-3),("get_min",),("pop",),("top",),("get_min",)],),[None,None,None,-3,None,0,-2]),
                                    (([("push",1),("push",1),("pop",),("get_min",)],),[None,None,None,1]),
                                    (([("push",2),("push",1),("push",3),("get_min",),("pop",),("pop",),("get_min",)],),[None,None,None,1,None,None,2])] + fuzz(_ms_ref, _ms_gen)),
        T("largest_rectangle", largest_rectangle_area, [(([2,1,5,6,2,3],),10),(([2,4],),4),(([1],),1),(([2,2,2],),6),(([6,2,5,4,5,1,6],),12),(([0],),0),(([1,2,3,4,5],),9)] + fuzz(_lr_ref, _lr_gen)),
    )
