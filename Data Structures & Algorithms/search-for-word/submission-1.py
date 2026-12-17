class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited: Set[Tuple[int, int]] = set()
        offsets = [(-1, 0), (0, -1), (1, 0), (0, 1)]

        def backtrack(currX, currY, currW):
            if len(currW) == 0 or (len(currW) == 1 and currW == board[currY][currX]):
                return True
            if currW[0] != board[currY][currX]:
                return False

            neighbours = [(currX - offX, currY - offY) for offX, offY in offsets]
            validNeighbours = [(nX, nY) for nX, nY in neighbours
                if 0 <= nX < len(board[0]) and 0 <= nY < len(board) and (nX, nY) not in visited]
            if not validNeighbours:
                return False
            
            # visited[(currX, currY)] = True
            visited.add((currX, currY))
            for vN in validNeighbours:
                if backtrack(vN[0], vN[1], currW[1:]):
                    return True
            
            # visited[(currX, currY)] = False
            visited.remove((currX, currY))
            return False
            
        for row in range(len(board)):
            for col in range(len(board[0])):
                if backtrack(col, row, word):
                    return True
        return False
            

            
