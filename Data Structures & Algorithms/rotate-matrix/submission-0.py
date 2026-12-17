class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix) - 1

        for row in range((n + 1) // 2):
            for col in range((n + 2) // 2):
                temp = matrix[n - col][row]

                matrix[n - col][row] = matrix[n - row][n - col]
                matrix[n - row][n - col] = matrix[col][n - row]
                matrix[col][n - row] = matrix[row][col]
                matrix[row][col] = temp
        # rows = [[None] * n for _ in range(n)]

        # for idx, row in enumerate(matrix):
        #     for idxx, new_row in enumerate(rows):
        #         new_row[idx] = row[idxx]
        
        # matrix = rows