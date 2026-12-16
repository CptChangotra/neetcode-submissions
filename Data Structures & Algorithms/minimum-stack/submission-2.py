class MinStack:

    def __init__(self):
        self.stack = []
        self.stackMins = []
        self.currMin = float('inf')

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.currMin = min(self.currMin, val)
        self.stackMins.append(self.currMin)

    def pop(self) -> None:
        if not self.stack: return
        temp = self.stack.pop()
        temp = self.stackMins.pop()
        if self.stackMins: 
            self.currMin = self.stackMins[-1]
        else:
            self.currMin = float('inf')
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.stackMins[-1]
