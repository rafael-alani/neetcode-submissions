from math import inf
class MinStack:

    def __init__(self):
        self.stack = []
        self.currentMin = inf

    def push(self, value: int) -> None:
        if value < self.currentMin:
            self.currentMin = value

        self.stack.append((value, self.currentMin))

    def pop(self) -> None:
        del self.stack[-1]

        if self.stack:
            self.currentMin = self.stack[-1][1]
        else:
            self.currentMin = inf
        
    def top(self) -> int:
        return self.stack[-1][0]
        
    def getMin(self) -> int:
        return self.stack[-1][1]

        
