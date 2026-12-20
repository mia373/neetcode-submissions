class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #multi-source BFS
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        ROWS, COLS = len(grid), len(grid[0])
        rottens = deque()
        res = 0
        
        # collect the initial rotten oranges
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    rottens.append((r, c))
        
        while rottens:
            length = len(rottens)
            # iterate one level at one minute
            for i in range(length):
                r, c = rottens.popleft()
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS or grid[nr][nc] != 1):
                        continue
                    grid[nr][nc] = 2
                    rottens.append((nr, nc))
            if len(rottens) == 0:
                break
            res += 1
            
        # check if any orange is still 1, return -1
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1
        
        return res
        