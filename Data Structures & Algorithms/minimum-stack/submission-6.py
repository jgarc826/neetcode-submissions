class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minStack:
            val = min(val,self.minStack[-1])
        self.minStack.append(val)
    def pop(self) -> None:
        if not self.stack:
            raise IndexError("Tried to pop empty stack")
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        if not self.stack:
            raise IndexError("Tried to get top from empty stack")
        return self.stack[-1]

    def getMin(self) -> int:
        if not self.stack:
            raise IndexError("Tried to get min from emtpy stack")
        return self.minStack[-1]
        
