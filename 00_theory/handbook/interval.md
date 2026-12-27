# Interval: techniques

> From the [Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/interval/) by Yangshun Tay and contributors (MIT License, see LICENSE.txt). Imported 2026-12-17 by tools/fetch_handbook.py. The full page also has corner cases and practice questions.

### Sort the array of intervals by its starting point

A common routine for interval questions is to sort the array of intervals by each interval's starting value. This step is crucial to solving the [Merge Intervals](https://leetcode.com/problems/merge-intervals/) question.

### Checking if two intervals overlap

Be familiar with writing code to check if two intervals overlap.

```py
def is_overlap(a, b):
  return a[0] < b[1] and b[0] < a[1]
```

### Merging two intervals

```py
def merge_overlapping_intervals(a, b):
  return [min(a[0], b[0]), max(a[1], b[1])]
```
