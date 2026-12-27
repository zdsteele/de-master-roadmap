# Patterns cheat-sheet: DSA + PySpark
The theory paragraph that used to head each problem guide (the guides themselves now live in each problem's docstring).
Read the matching section before you start a set. No solutions here, only the ideas behind each family.

## DSA

### 01 Arrays & Strings

Format of each entry: **Task → Examples (with why) → Constraints → Target complexity → Edge cases to test**. Hints were removed on purpose - ask for one only if you're stuck.

---

### 02 Hashmaps & Sets

---

### 03 Two Pointers


### 04 Stacks & Queues


### 05 Linked Lists


### 06 Binary Search

1. *Exact match:* `lo, hi = 0, n-1; while lo <= hi: mid = (lo+hi)//2 ...` return index or -1.
2. *First True (condition-based):* `lo, hi = 0, n; while lo < hi: mid = (lo+hi)//2; if pred(mid): hi = mid else: lo = mid+1` → `lo` is the first index where pred is True.
"Binary search on the answer": when the *answer* is a number in a range and "is `x` big enough?" is monotonic (Koko, perfect square, capacity problems). Most bugs are off-by-one in `lo/hi/mid` — test length 1 and 2 arrays.

### 07 Sliding Window

* *Fixed window (size k):* compute the first window, then slide: add `a[i]`, remove `a[i-k]`. O(n).
* *Variable window:* `for r in range(n): add a[r]; while window invalid: remove a[l]; l += 1; update answer with r-l+1`. Every element enters and leaves once → O(n).
Needs an O(1) validity check → maintain a count dict / running sum / distinct counter incrementally. Use when the problem says "contiguous subarray/substring" + max/min length or count with a constraint.

### 08 Trees

**Theory.** Binary tree: each node ≤ 2 children. *Recursion recipe:* base case (`None`), recurse left & right, combine. **DFS** orders: pre (node,L,R), in (L,node,R), post (L,R,node). **BFS** = queue, level by level (`deque`, process `len(queue)` nodes per level). **BST** invariant: *everything* in the left subtree < node < *everything* in the right subtree; in-order traversal is sorted. Recursion depth in Python is ~1000 → for skewed trees know the iterative version. Trie: tree keyed by characters (prefix search).

### 09 Heaps & Priority Queues


### 10 Recursive Backtracking

```python
def backtrack(start, path):
    if is_solution(path): res.append(path[:])   # COPY the path
    for choice in choices(start):
        if not valid(choice): continue          # prune early
        path.append(choice); backtrack(next_start, path); path.pop()
```
Before coding, answer: *what is one level?* *what are the branches?* *when is it a leaf?* *how do I avoid duplicates* (sort + skip equal / `start` index / `used` set)? Complexities are exponential: subsets O(2ⁿ·n), permutations O(n!·n).

### 11 Graphs

* *Representations:* adjacency list `dict[node] -> list` (default, O(V+E)), adjacency matrix (dense, O(V²)), edge list. A grid is an implicit graph with 4 (or 8) neighbours.
* **DFS** (recursion/stack): connected components, flood fill, cycle detection, path existence. **BFS** (`deque`): *shortest path in an unweighted graph*, level order, multi-source spreading. Mark `visited` when you **enqueue**, not when you dequeue.
* **Topological sort** (DAG only): Kahn's algorithm (indegree queue) — if you can't output all nodes there is a cycle; or DFS with 3 colours (unvisited / in-stack / done).
* **Dijkstra:** min-heap of `(dist, node)`, non-negative weights, O((V+E) log V). **MST:** Prim (heap, grow from a node) or Kruskal (sort edges + union-find).

### 12 Dynamic Programming

1. **State:** what does `dp[i]` mean, in a sentence? 2. **Recurrence:** how does `dp[i]` depend on smaller states? 3. **Base cases.** 4. **Order** (small → large). 5. **Answer** location and **space compression**.
*Top-down* = recursion + `@functools.cache` (easiest to derive); *bottom-up* = table/loop (no recursion limit). Write both for each problem at least once. Families here: 1-D linear (stairs, rob, jump), 2-D grid (paths), sequence (LIS, LCS), unbounded knapsack (coin change), Kadane.

### 13 Bit Manipulation


## PySpark

### 01 DataFrame basics

Your function gets DataFrame(s) and must **return a DataFrame with exactly the listed columns, in that order**. Row order doesn't matter. Hints on request only.
**Spark 4 note:** ANSI mode is ON by default — operations that were forgiving in older Spark (bad casts, missing map keys) raise errors.

### 02 Aggregations & joins


### 03 Window functions & DE patterns


### 04 Arrays, structs, maps & JSON


### 05 Performance & reading plans


