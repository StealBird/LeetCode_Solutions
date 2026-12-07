class Solution:
    def decodeString(self, s: str) -> str:
        st = []

        for ch in s:
            if ch != ']':
                st.append(ch)
            else:
                string = []
                while st[-1] != '[':
                    string.append(st.pop())

                string.reverse()
                st.pop()
                num = []
                while st and st[-1].isdigit():
                    num.append(st.pop())

                num.reverse()
                repeat = int("".join(num))
                repeated = []

                for _ in range (repeat):
                    repeated.extend(string)
                for c in repeated:
                    st.append(c)
        result = []

        while st:
            result.append(st.pop())
        result.reverse()

        return "".join(result)
        