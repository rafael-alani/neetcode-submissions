class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # simulate this 
        # for each discrete time step add position += speed * 1
        # create a new array where we keep only monotonic positions ... 6 ..
        # remove postions which have neg gradient  
        # return len(position)

        # O(n) space, O(n * t) - simulations steps 

        # find slowest, just jump in time where it reaches target - not working

        # position.sort()
        # newPos = []
        # newSpeed = []
        # minPos = 0

        # while minPos < target:
        #     position = [p + s for p, s in zip (position, speed)]
        #     currMin = position[0]

        #     for idx, (car, s) in enumerate(zip(position, speed)):
        #         currMin = min(car, currMin)

        #         if idx + 1 < len(position) and car >= position[idx + 1]:
        #             continue
                
        #         newPos.append(car)
        #         newSpeed.append(s)

        #     position = newPos
        #     speed = newSpeed
        #     newPos = []
        #     newSpeed = []

        #     minPos = max(minPos, currMin)
        
        # return len(position)

        pairs = [[p, s] for p, s in zip(position, speed)]

        pairs.sort(reverse = True)

        stack = []
        stack.append(pairs[0])

        for p, s in pairs:
            t = (target - p) / s
            p1, s1 = stack[-1]

            t1 = (target - p1) / s1

            if t <= t1:
                continue
            
            else:
                stack.append([p, s])
        
        return len(stack)

