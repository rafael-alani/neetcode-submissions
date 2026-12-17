class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # gradient direction vector.. -1 1 ..
        # grad 1 -> res 1
        # grad -1 start counting 
        #   if reach end of array all have 0
        #   else count reached until next grad 1
        # O(n) space time
        # but we don't need the whole vector so O(1) space is good

        undetermined = []
        res = [0] * len(temperatures)
        for i in range(len(temperatures)):

            while undetermined and undetermined[-1][1] < temperatures[i]:
                res[undetermined[-1][0]] = i - undetermined[-1][0]
                undetermined.pop()

            undetermined.append((i, temperatures[i]))
        
        return res