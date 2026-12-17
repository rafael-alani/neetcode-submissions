from collections import Counter

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        def isValidNine(nine):
            nums = [entry for entry in nine if entry != "." ]
            return len(nums) == len(set(nums))


        for i in range (9):
            if not isValidNine(board[i]):
                return False
            if not isValidNine([board[j][i] for j in range(9)]):
                return False

        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                if not isValidNine([num 
                    for row in board[i:i+3]
                    for num in row[j:j+3]
                    ]):
                    return False
        
        return True