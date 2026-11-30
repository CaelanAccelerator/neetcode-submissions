# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head
        prev = None
        while fast and fast.next:
            fast = fast.next.next
            prev = slow
            slow = slow.next
        h = slow.next
        slow.next = None

        def reverse(h):
            if not h or not h.next:
                return h
            last = reverse(h.next)
            h.next.next = h
            h.next = None
            return last
        ls2 = reverse(h)
        ls1 = head
        while ls1 and ls2:
            next1 = ls1.next
            next2 = ls2.next

            ls1.next = ls2
            ls2.next = next1

            ls1 = next1
            ls2 = next2
        if ls2:
            ls2.next = ls1


        