# Recursion: techniques

> From the [Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/recursion/) by Yangshun Tay and contributors (MIT License, see LICENSE.txt). Imported 2026-12-17 by tools/fetch_handbook.py. The full page also has corner cases and practice questions.

### Memoization

In some cases, you may be computing the result for previously computed inputs. Let's look at the Fibonacci example again. `fib(5)` calls `fib(4)` and `fib(3)`, and `fib(4)` calls `fib(3)` and `fib(2)`. `fib(3)` is being called twice! If the value for `fib(3)` is memoized and used again, that greatly improves the efficiency of the algorithm and the time complexity becomes O(n).
