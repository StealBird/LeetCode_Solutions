class MyQueue:

    def __init__(self):
        self.s2 = []
        self.s1 = []
        

    def push(self, x: int) -> None:
        self.s1.append(x)
        

    def pop(self) -> int:
        if not self.s1 and not self.s2:
            return
        if not self.s2:
            while self.s1:
                self.s2.append(self.s1.pop())
        return self.s2.pop()
        

    def peek(self) -> int:
        if self.s2:
            return self.s2[-1]
        if self.s1:
            while self.s1:
                self.s2.append(self.s1.pop())

            return self.s2[-1]
        return -1        

    def empty(self) -> bool:
        return not self.s1 and not self.s2
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()