class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        pacific = set()
        atlantic = set()

        def dfs(row, col, visited):
            if (row, col) in visited:
                return

            visited.add((row, col))

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                r, c = row + dr, col + dc

                if (0 <= r < rows and
                    0 <= c < cols and
                    heights[r][c] >= heights[row][col]):
                    dfs(r, c, visited)

        for r in range(rows):
            dfs(r, 0, pacific)
            dfs(r, cols - 1, atlantic)

        for c in range(cols):
            dfs(0, c, pacific)
            dfs(rows - 1, c, atlantic)

        return [[r, c] for r, c in pacific & atlantic]
        # just a maze where we guarantee 2 exits
        # rows, cols = len(heights), len(heights[0])
        # canReach: List[List[Tuple[bool, bool]]] = [[None] * cols
        #     for _ in range(rows)]

        # def dfs(row, col):
        #     nonlocal rows, cols
        #     if row == 0 or col == 0 or row == rows - 1 or col == cols - 1:
        #         touch = (False, False)
        #         if row == 0 or col == 0:
        #             touch = (True, touch[1])
        #         if row == rows - 1 or col == cols - 1:
        #             touch = (touch[0], True)
        #         canReach[row][col] = touch

        #     if canReach[row][col]:
        #         return

        #     offset = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        #     neighbours = [(row + oR, col + oC) for oR, oC in offset]
        #     valid_n = [(r, c) for r, c in neighbours 
        #         if 0 <= r < rows and 0 <= c < cols]
            

        #     touch = (False, False)
        #     for r, c in valid_n:
        #         if heights[r][c] <= heights[row][col]:
        #             if not canReach[r][c]:
        #                 dfs(r, c)
        #             touchNeigh = canReach[r][c]
        #             touch = (touch[0] or touchNeigh[0], touch[1] or touchNeigh[1])

        #     canReach[row][col] = touch
                
        # res = []
        # for row in range(rows):
        #     for col in range(cols):
        #         dfs(row, col)
        #         touch = canReach[row][col]
        #         if touch[0] and touch[1]:
        #             res.append((row, col))
        
        # return res
        

