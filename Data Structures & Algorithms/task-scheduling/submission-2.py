class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        hp = []
        dq = deque()
        count = Counter(tasks)
        for task, freq in count.items():
            heapq.heappush(hp,(-freq, task))
        cycles = 0
        while hp or dq:
            cycles += 1
            if hp:
                freq, task = heapq.heappop(hp)
                if freq + 1 < 0:
                    dq.append((freq, task, cycles + n))
            if dq and dq[0][2] <= cycles:
                freqD, taskD, _ = dq.popleft()
                heapq.heappush(hp, (freqD + 1, taskD))
        return cycles