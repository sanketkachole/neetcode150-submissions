class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        

        rows = len(matrix)
        cols = len(matrix[0])

        # Check whether the first row originally contains zero.
        first_row_zero = any(matrix[0][col] == 0 for col in range(cols))

        # Check whether the first column originally contains zero.
        first_col_zero = any(matrix[row][0] == 0 for row in range(rows))

        # Step 1: Use the first row and column as markers.
        for row in range(1, rows):
            for col in range(1, cols):

                if matrix[row][col] == 0:
                    matrix[row][0] = 0
                    matrix[0][col] = 0

        # Step 2: Set interior cells to zero using the markers.
        for row in range(1, rows):
            for col in range(1, cols):

                if matrix[row][0] == 0 or matrix[0][col] == 0:
                    matrix[row][col] = 0

        # Step 3: Zero the first row if it originally contained zero.
        if first_row_zero:
            for col in range(cols):
                matrix[0][col] = 0

        # Step 4: Zero the first column if it originally contained zero.
        if first_col_zero:
            for row in range(rows):
                matrix[row][0] = 0