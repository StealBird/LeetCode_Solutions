class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        
        ans = []

        for t in tokens:
            if t in "+-*/":
                b = ans.pop()
                a = ans.pop()

                if t == '+': ans.append(a+b)
                elif t == '-': ans.append(a-b)
                elif t == '*': ans.append(a*b)
                else: ans.append(int(a/b))
            else:
                ans.append(int(t))
        return ans[-1]