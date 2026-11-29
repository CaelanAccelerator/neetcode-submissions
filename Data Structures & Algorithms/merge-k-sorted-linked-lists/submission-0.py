from _heapq import heappop
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        hp = []
        for i, ls in enumerate(lists):
            if ls:
                heapq.heappush(hp, (ls.val, i, ls))
        dummy = cur = ListNode()
        while hp:
            val, i, ls = heappop(hp)
            cur.next = ListNode(val)
            cur = cur.next
            ls = ls.next
            if ls:
                heapq.heappush(hp, (ls.val, i, ls))
        return dummy.next