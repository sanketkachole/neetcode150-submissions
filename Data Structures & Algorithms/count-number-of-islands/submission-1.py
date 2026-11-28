class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        num_rows = len(grid)
        num_cols = len(grid[0])
        islands = 0
        visited = set()
        directions = [
            (-1, 0),
            (+1, 0),
            (0, -1),
            (0, +1)
        ]
        for row_idx in range(num_rows):
            for col_idx in range(num_cols):
                if grid[row_idx][col_idx] != "1" or (row_idx,col_idx) in visited:
                    continue
                islands += 1
                queue = deque([(row_idx,col_idx)])
                visited.add((row_idx,col_idx))
                
                while queue:
                    current_row, current_col = queue.popleft()
                    for dr, dc in directions:
                        next_row = current_row + dr
                        next_col = current_col + dc
                        if (
                            0 <= next_row < num_rows
                            and 0 <= next_col < num_cols
                            and grid[next_row][next_col] == "1"
                            and  (next_row, next_col) not in visited
                        ):
                            visited.add((next_row, next_col))
                            queue.append((next_row, next_col))

                        
        return islands

