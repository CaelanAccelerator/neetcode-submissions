class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        dead = set(deadends)
        if '0000' in dead:
            return -1
        dist = 0
        dq = deque(['0000'])

        while dq:
            for _ in range(len(dq)):
                cur = dq.popleft()
                if cur == target:
                    return dist
                for i in range(4):
                    digit = cur[i]
                    for delta in (1,-1):
                        nextdigit = (int(digit) + delta)%10
                        nextPass = cur[:i] + str(nextdigit) + cur[i + 1:]
                        if nextPass not in dead:
                            dead.add(nextPass)
                            dq.append(nextPass)
            dist += 1
        return -1