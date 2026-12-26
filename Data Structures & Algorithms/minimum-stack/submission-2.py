class MinStack:

    def __init__(self):
        self.stack = []
        self.minimum = None

    def push(self, val: int) -> None:
        self.stack.append(val)
        
        if self.minimum is None or self.minimum == []:
            self.minimum = [val]
        elif val <= self.minimum[-1]:
            self.minimum.append(val)

    def pop(self) -> None:
        removed = self.stack.pop()
        if self.minimum[-1] == removed:
            self.minimum.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minimum[-1]
        
