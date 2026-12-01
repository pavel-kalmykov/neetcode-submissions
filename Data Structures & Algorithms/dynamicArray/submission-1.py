class DynamicArray:
    
    def __init__(self, capacity: int):
        self.container = [None] * capacity
        self.capacity = capacity
        self.len = 0

    def get(self, i: int) -> int:
        return self.container[i]

    def set(self, i: int, n: int) -> None:
        self.container[i] = n

    def pushback(self, n: int) -> None:
        if self.len == self.capacity:
            self.resize()
        self.container[self.len] = n
        self.len += 1

    def popback(self) -> int:
        n = self.container[self.len - 1]
        self.len -= 1
        return n

    def resize(self) -> None:
        self.container += [None] * self.capacity
        self.capacity *= 2

    def getSize(self) -> int:
        return self.len
    
    def getCapacity(self) -> int:
        return self.capacity
