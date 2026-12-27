# Tree: techniques

> From the [Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/tree/) by Yangshun Tay and contributors (MIT License, see LICENSE.txt). Imported 2026-12-17 by tools/fetch_handbook.py. The full page also has corner cases and practice questions.

### Use recursion

Recursion is the most common approach for traversing trees. When you notice that the subtree problem can be used to solve the entire problem, try using recursion.

When using recursion, always remember to check for the base case, usually where the node is `null`.

Sometimes it is possible that your recursive function needs to return two values.

### Traversing by level

When you are asked to traverse a tree by level, use breadth-first search.

### Summation of nodes

If the question involves summation of nodes along the way, be sure to check whether nodes can be negative.
