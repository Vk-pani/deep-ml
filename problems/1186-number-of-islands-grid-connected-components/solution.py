def count_islands(grid):
    if not grid:
        return 0

    rows = len(grid)
    visited = set()
    islands = 0

    def dfs(r, c):
        if (
            r < 0 or r >= rows or
            c < 0 or c >= len(grid[r]) or
            grid[r][c] == 0 or
            (r, c) in visited
        ):
            return

        visited.add((r, c))

        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    for r in range(rows):
        for c in range(len(grid[r])):  # Handles empty rows safely
            if grid[r][c] == 1 and (r, c) not in visited:
                islands += 1
                dfs(r, c)

    return islands