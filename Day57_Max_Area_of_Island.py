
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        maximum = 0

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 1:
                    stack = [(r, c)]
                    grid[r][c] = 0
                    area = 0

                    while stack:
                        x, y = stack.pop()
                        area += 1

                        directions = [
                            (1, 0),
                            (-1, 0),
                            (0, 1),
                            (0, -1)
                        ]

                        for dx, dy in directions:
                            nx = x + dx
                            ny = y + dy

                            if (0 <= nx < rows and
                                0 <= ny < cols and
                                grid[nx][ny] == 1):

                                grid[nx][ny] = 0
                                stack.append((nx, ny))

                    maximum = max(maximum, area)

        return maximum
