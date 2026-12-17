class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited: Set[Tuple[int, int]] = set()
        offsets = [(-1, 0), (0, -1), (1, 0), (0, 1)]

        # def backtrack(currX, currY, currW):
        #     if len(currW) == 0 or (len(currW) == 1 and currW == board[currY][currX]):
        #         return True
        #     if currW[0] != board[currY][currX]:
        #         return False

        #     neighbours = [(currX - offX, currY - offY) for offX, offY in offsets]
        #     validNeighbours = [(nX, nY) for nX, nY in neighbours
        #         # (nX, nY) not in visited
        #         if 0 <= nX < len(board[0]) and 0 <= nY < len(board) and board[nX][nY] != '#']
        #     if not validNeighbours:
        #         return False
            
        #     # visited[(currX, currY)] = True
        #     # visited.add((currX, currY))
        #     board[currX][currY] = '#'
        #     for vN in validNeighbours:
        #         if backtrack(vN[0], vN[1], currW[1:]):
        #             return True
            
        #     # visited[(currX, currY)] = False
        #     # visited.remove((currX, currY))
        #     board[currX][currY] = word[currL]
        #     return False
        def backtrack(currX, currY, currL):
            if len(word) == currL or (len(word) == currL + 1 and word[currL] == board[currY][currX]):
                return True
            if word[currL] != board[currY][currX]:
                return False

            neighbours = [(currX - offX, currY - offY) for offX, offY in offsets]
            validNeighbours = [(nX, nY) for nX, nY in neighbours
                # (nX, nY) not in visited
                if 0 <= nX < len(board[0]) and 0 <= nY < len(board) and board[nY][nX] != '#']
            if not validNeighbours:
                return False
            
            # visited[(currX, currY)] = True
            # visited.add((currX, currY))
            board[currY][currX] = '#'
            for vN in validNeighbours:
                if backtrack(vN[0], vN[1], currL + 1):
                    return True
            
            # visited[(currX, currY)] = False
            # visited.remove((currX, currY))
            board[currY][currX] = word[currL]
            return False
            
        for row in range(len(board)):
            for col in range(len(board[0])):
                if backtrack(col, row, 0):
                    return True
        return False
            

            
