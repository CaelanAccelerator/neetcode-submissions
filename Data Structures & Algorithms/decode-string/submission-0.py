class Solution:
    def decodeString(self, s: str) -> str:
        st = []
        num = 0
        string = ''
        for x in s:
            if x == ']':
                prevn, prevs = st.pop()
                string = prevs + prevn * string
            elif x == '[':
                st.append((num, string))
                num = 0
                string = ''
            elif x.isdigit():
                num = num * 10 + int(x)
            else:
                string += x
        return string
