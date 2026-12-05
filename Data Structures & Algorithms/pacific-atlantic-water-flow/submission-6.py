class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        pacific_set = set()
        atlantic_set = set()
        num_rows = len(heights)
        num_cols = len(heights[0])

        def dfs(row, col, visited_set):

            direction = [
                (1, 0),
                (-1, 0),
                (0, 1),
                (0, -1)
            ]
            

            stack = [(row, col)]
            visited_set.add((row, col))

            while stack:
                current_row, current_col = stack.pop()
                for dr, dc in direction:
                    next_row = current_row + dr
                    next_col = current_col + dc
                    if (
                        0 <= next_row < num_rows
                        and 0 <= next_col < num_cols
                        and heights[next_row][next_col] >= heights[current_row][current_col]
                        and (next_row, next_col) not in visited_set
                        ):
                        visited_set.add((next_row, next_col))
                        stack.append((next_row, next_col))

        for col in range(num_cols):
            dfs(0, col, pacific_set)
        for row in range(num_rows):
            dfs(row, 0, pacific_set)
        for col in range(num_cols):
            dfs(num_rows - 1, col, atlantic_set)
        for row in range(num_rows):
            dfs(row, num_cols - 1, atlantic_set)
            
        results = []
        
        for row in range(num_rows):
            for col in range(num_cols):
                if (row, col) in pacific_set and (row, col) in atlantic_set:
                    results.append([row, col])
        return results


