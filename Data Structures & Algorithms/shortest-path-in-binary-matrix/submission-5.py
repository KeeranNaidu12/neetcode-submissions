class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        n = len(grid)
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:
            return -1 
        dir = [(1,0),(0,1),(-1,0),(-1,1),(1,-1),(0,-1),(-1,-1),(1,1)]

        q = collections.deque([(0,0)])
        grid[0][0] = 1 
        length = 1

        while q:
            for _ in range(len(q)):
                r,c = q.popleft()
                if r == n-1 and c == n-1:
                    return length
                for dr,dc in dir:
                    nr, nc = r +dr , c + dc
                    if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                        grid[nr][nc] =1
                        q.append((nr,nc))
            length += 1
        return -1
                    


        