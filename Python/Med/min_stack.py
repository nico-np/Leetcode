class MinStack:

    def __init__(self):
        self.pila = []
        self.minimo = []

    def push(self, value: int) -> None:
        self.pila.append(value)
        if len(self.minimo) == 0:
            self.minimo.append(value)
        else:
            if value > self.minimo[-1]:
                self.minimo.append(self.minimo[-1])
            else:
                self.minimo.append(value)


    def pop(self) -> None:
        self.pila.pop()
        self.minimo.pop()

    def top(self) -> int:
        return self.pila[-1]

    def getMin(self) -> int:
        return self.minimo[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()