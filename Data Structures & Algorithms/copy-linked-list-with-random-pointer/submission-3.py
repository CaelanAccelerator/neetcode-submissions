"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dct = defaultdict(lambda: Node(0))
        dct[None] = None
        old = head
        while old:
            dct[old].val = old.val
            dct[old].next = dct[old.next]
            dct[old].random = dct[old.random]
            old = old.next
        return dct[head]

