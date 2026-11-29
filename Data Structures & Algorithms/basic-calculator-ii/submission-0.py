class Solution:
    def calculate(self, s: str) -> int:
        res = []
        prerator = '+'
        curnum = 0
        for i, x in enumerate(s):
            if x.isdigit():
                curnum = curnum * 10 + int(x)
            if x in '+-*/' or i == len(s) - 1:
                if prerator == '+':
                    res.append(curnum)
                elif prerator == '-':
                    res.append(-curnum)
                elif prerator == '*':
                    res.append(curnum * res.pop())
                else:
                    res.append(int(res.pop() / curnum))
                prerator = x
                curnum = 0
        return sum(res)