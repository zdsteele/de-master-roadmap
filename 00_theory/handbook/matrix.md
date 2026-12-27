# Matrix: techniques

> From the [Tech Interview Handbook](https://www.techinterviewhandbook.org/algorithms/matrix/) by Yangshun Tay and contributors (MIT License, see LICENSE.txt). Imported 2026-12-17 by tools/fetch_handbook.py. The full page also has corner cases and practice questions.

### Creating an empty N x M matrix

For questions involving traversal or dynamic programming, you almost always want to make a copy of the matrix with the same size/dimensions that is initialized to empty values to store the visited state or dynamic programming table. Be familiar with such a routine in your language of choice:

This can be done easily in Python in one line.

```py
# Assumes that the matrix is non-empty
zero_matrix = [[0 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
```

Copying a matrix in Python is:

```py
copied_matrix = [row[:] for row in matrix]
```

### Converting between 1D and 2D indices

An `m x n` matrix can be treated as a one-dimensional array with `m * n` elements. Given a zero-based index in that array, divide it by the number of columns to get the row and use the remainder to get the column:

```py
row = index // num_columns
col = index % num_columns
```

To convert a row and column back into a one-dimensional index:

```py
index = row * num_columns + col
```

This technique can be useful when applying algorithms such as binary search to a matrix.

### Transposing a matrix

The transpose of a matrix is found by interchanging its rows into columns or columns into rows.

Many grid-based games can be modeled as a matrix, such as Tic-Tac-Toe, Sudoku, Crossword, Connect 4, Battleship, etc. It is not uncommon to be asked to verify the winning condition of the game. For games like Tic-Tac-Toe, Connect 4 and Crosswords, where verification has to be done vertically and horizontally, one trick is to write code to verify the matrix for the horizontal cells, transpose the matrix, and reuse the logic for horizontal verification to verify originally vertical cells (which are now horizontal).

Transposing a matrix in Python is simply:

```py
transposed_matrix = [[matrix[i][j] for i in range(len(matrix))] for j in range(len(matrix[0]))]
```
