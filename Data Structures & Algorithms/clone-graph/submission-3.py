"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        dct = defaultdict(Node)

        if not node:
            return None
        dq = deque()
        dct[node] = Node(node.val)
        dq.append(node)
        while dq:
            cur = dq.popleft()
            for n in cur.neighbors:
                if n not in dct:
                    dq.append(n)
                    dct[n] = Node(n.val)
                dct[cur].neighbors.append(dct[n])
        return dct[node]