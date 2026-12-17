class Solution:
    # class Node:
        # def __init__(self, val = 0):
        #     self.val = val
        #     self.adj = []

    def numIslands(self, grid: List[List[str]]) -> int:
        # nodes = []
        # for row in grid:
        #     for el in row:
        #         nodes.append(self.Node(el))
        
        # offset = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        # for row_id in len(grid):
        #     for col_id in len(grid[0]):
        rows, cols = len(grid), len(grid[0])
        countIslands, countSeas = 0, 0

        def get_valid_neigbouring_nodes(row, col):
            nonlocal rows, cols
            offset = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            neighbours = [(row + offX, col + offY) for offX, offY in offset]
            valid_neigbours = [(r, c) for r, c in neighbours 
                if 0 <= r < rows and 0 <= c < cols and grid[r][c] == "1"]

            return valid_neigbours
        

        def dfs(row, col):
            nonlocal countIslands, countSeas
            currVal = grid[row][col]
            if currVal == "0":
                return 
            grid[row][col] = "0"

            # if val: 
            #     grid[row][col] = countIslands + 1
            # else:
            #     grid[row][col] = -1 * countSeas

            for nX, nY in get_valid_neigbouring_nodes(row, col):
                dfs(nX, nY)

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1":
                    countIslands += 1
                    dfs(row, col)


        return countIslands



