class MinStack:

    def __init__(self):
        self.m = []
        self.ar = []

    def push(self, val: int) -> None:
        self.ar.append(val)
        if len(self.ar) == 1:
            self.m.append(val)
        if val <= self.m[-1]:
            self.m.append(val)


    def pop(self) -> None:
        
        if self.m[-1] == self.ar[-1]:
            self.m.pop()
        self.ar.pop()
            

    def top(self) -> int:
        return self.ar[-1]

    def getMin(self) -> int:
        if len(self.m) > 0:
            return self.m[-1]
        else:
            return 0
