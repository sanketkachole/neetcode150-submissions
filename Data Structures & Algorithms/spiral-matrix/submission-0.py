class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        
        result = []

        # Initialize the four boundaries.
        top = 0
        bottom = len(matrix) - 1
        left = 0
        right = len(matrix[0]) - 1

        # Continue while there are rows and columns remaining.
        while top <= bottom and left <= right:

            # 1. Traverse the top row: left -> right
            for col in range(left, right + 1):
                result.append(matrix[top][col])

            # Top row is completed. Shrink top boundary.
            top += 1

            # 2. Traverse the right column: top -> bottom
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])

            # Right column is completed. Shrink right boundary.
            right -= 1

            # 3. Traverse the bottom row: right -> left
            # Check that a bottom row still exists.
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])

                # Bottom row is completed.
                bottom -= 1

            # 4. Traverse the left column: bottom -> top
            # Check that a left column still exists.
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])

                # Left column is completed.
                left += 1

        return result












