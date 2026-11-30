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
        dct = defaultdict(Node)
        dummy = cur = Node(0)
        old = head
        while old:
            if old in dct:
               cur.next = dct[old]
            else:
                cur.next = Node(old.val)
                dct[old] = cur.next
            cur = cur.next
            if old.random:
                if old.random in dct:
                    cur.random = dct[old.random]
                else:
                    cur.random = Node(old.random.val)
                    dct[old.random] = cur.random
            else:
                cur.random = None
            old = old.next
        return dummy.next

