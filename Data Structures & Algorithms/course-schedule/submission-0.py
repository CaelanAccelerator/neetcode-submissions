class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indeg = [0] * numCourses
        for course, prerequisite in prerequisites:
            graph[prerequisite].append(course)
            indeg[course] += 1

        noPreReq = [i for i, deg in enumerate(indeg) if deg == 0]
        dq = deque(noPreReq)
        while dq:
            course = dq.popleft()
            for nxt in graph[course]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    dq.append(nxt)
        for deg in indeg:
            if deg > 0:
                return False
        return True