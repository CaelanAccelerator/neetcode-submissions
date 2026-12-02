class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        def transferable(begin, end):
            diff = 0
            for i in range(len(end)):
                if begin[i] != end[i]:
                    diff += 1
                if diff > 1:
                    return False
            return True

        visited = set()

        res = 0
        dq = deque()
        dq.append(beginWord)
        while dq:
            res += 1
            for _ in range(len(dq)):
                cur = dq.popleft()
                if cur == endWord:
                    return res
                for word in wordList:
                    if word not in visited and transferable(cur, word):
                        visited.add(word)
                        dq.append(word)

        return 0
