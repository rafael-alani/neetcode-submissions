class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        
        l, r = 0, rows * cols - 1
        while l <= r:
            m = l + (r - l) // 2
            row = m // cols
            col = m % cols

            num = matrix[row][col] 
            if target > num:
                l = m + 1
            elif target < num:
                r = m - 1
            else:
                print ((row, col))
                return True
        
        return False
        # l, r = 0, len(matrix[0]) - 1
        # b, t = 0 , len(matrix) - 1

        # row, col = -1, -1
        # while l <= r:
        #     m = l + (r - l) // 2
        #     if matrix[0][m] > target:
        #         r = m - 1
        #     elif matrix[len(matrix) - 1][m] < target:
        #         l = m + 1
        #     else:
        #         col = m
        #         break
        
        # while b <= t:
        #     m = b + (t - b) // 2
        #     if matrix[m][0] > target:
        #         t = m - 1
        #     elif matrix[m][len(matrix[0]) - 1] < target:
        #         b = m + 1
        #     else:
        #         row = m
        #         break
        
        # print((row, col))
        # if row == - 1 or col == -1:
        #     return False
        # else:
        #     return True


        # but moving over them ast the sam tiem makes it hard 
        # can't change both of indexes in the same step
        # while l <= r or b <= t:
        #     row = t
        #     col = r

        #     if randint(0, 1) == 0:
        #         row = l + (r - l) // 2
        #         if matrix[row][col] == target:
        #             return True
        #         elif matrix[row][col] >= target:
        #             r = row - 1
                    
        #     else:
        #         col = b + (t - b) // 2

            