class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        change = [0, 0]

        for b in bills:
            if b == 5:
                change[0] += 1
            elif b == 10:
                change[0] -= 1
                change[1] += 1

                if change[0] < 0:
                    return False
            elif b == 20:
                if change[1] and change[0]:
                    change[1] -= 1
                    change[0] -= 1
                else: 
                    change[0] -= 3
                    
                    if change[0] < 0:
                        return False


        return True 
