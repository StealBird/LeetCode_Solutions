
class Solution:
    def calculate(self, s: str) -> int:
        s = s.replace(" ", "")
        stack = []
        ans = []
        num = ""

        # Infix to Postfix conversion
        for char in s:

            if char.isdigit():
                num += char

            else:
                if num:
                    ans.append(num)
                    num = ""

                while stack and self.priority(stack[-1]) >= self.priority(char):
                    ans.append(stack.pop())

                stack.append(char)

        # Add the last number
        if num:
            ans.append(num)

        # Empty remaining operators
        while stack:
            ans.append(stack.pop())

        return self.evaluate(ans)

    def priority(self, s: str) -> int:
        if s in "+-":
            return 1
        if s in "*/":
            return 2
        return 0

    def evaluate(self, ans: list) -> int:
        stack = []

        for char in ans:
            if char not in "+-*/":
                stack.append(int(char))

            else:
                b = stack.pop()
                a = stack.pop()

                if char == '+':
                    stack.append(a + b)
                elif char == '-':
                    stack.append(a - b)
                elif char == '*':
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))

        return stack[-1]
