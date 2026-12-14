class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1

        q = collections.deque([(0, 0)])        # 1. start with (0, 0) in the queue
        grid[0][0] = 1                         # 2. = 1 to mark it visited
        length = 1
        directions = [(1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]   # 3. one name

        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                if r == n-1 and c == n-1:
                    return length
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] = 1
                        q.append((nr, nc))
            length += 1                        # 4. lined up with "for _", once per level
        return -1                              # 5. no path found
        
        