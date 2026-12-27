# Binary and bit manipulation: techniques

> From the [Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/binary/) by Yangshun Tay and contributors (MIT License, see LICENSE.txt). Imported 2026-12-17 by tools/fetch_handbook.py. The full page also has corner cases and practice questions.

Questions involving binary representations and bitwise operations are asked sometimes and you must be absolutely familiar with how to convert a number from decimal form into binary form (and vice versa) in your chosen programming language.

Some helpful utility snippets:

| Technique | Code |
| --- | --- |
| Test kth bit is set | `num & (1 << k) != 0` |
| Set kth bit | `num \|= (1 << k)` |
| Turn off kth bit | `num &= ~(1 << k)` |
| Toggle the kth bit | `num ^= (1 << k)` |
| Multiply by 2k | `num << k` |
| Divide by 2k | `num >> k` |
| Check if a number is a power of 2 | `(num & num - 1) == 0` or `(num & (-num)) == num` |
| Swapping two variables | `num1 ^= num2; num2 ^= num1; num1 ^= num2` |
