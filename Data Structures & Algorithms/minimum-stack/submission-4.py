class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minStack:
            self.minStack.append(val)
        else:
            if self.minStack[-1] > val:
                self.minStack.append(val)
            else:
                self.minStack.append(self.minStack[-1])
    def pop(self) -> None:
        try:
            self.stack.pop()
            self.minStack.pop()
        except IndexError:
            print(f"Stack was empty")

    def top(self) -> int:
        try:
            return self.stack[-1]
        except IndexError:
            print(f"Stack was empty")

    def getMin(self) -> int:
        try:
            return self.minStack[-1]
        except IndexError:
            print(f"Stack was empty")
        
        
