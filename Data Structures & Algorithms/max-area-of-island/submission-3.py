class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [[0, -1], [0, 1], [1, 0], [-1, 0]]
        ROWS, COLS = len(grid), len(grid[0])
        max_area = 0
        
        def bfs(r, c):
            res = 0
            q = deque()
            q.append((r, c))
            grid[r][c] = 0
            while q:
                row, col = q.popleft()
                # why can't I reset r, c to 0 in this line?
                res += 1
                for dr, dc in directions: 
                    nr, nc = row + dr, col + dc
                    if (nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or grid[nr][nc] == 0):
                        continue
                    q.append((nr, nc))
                    grid[nr][nc] = 0
            return res
           
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    curr_area = bfs(r, c)
                    max_area = max(curr_area, max_area)
                    
        return max_area
        