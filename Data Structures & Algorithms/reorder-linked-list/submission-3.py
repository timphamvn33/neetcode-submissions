# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        # find the middle node using slow fast


        slow, fast = head, head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        curr1 = slow.next
        slow.next = None
        prev = None

        while curr1:
            next = curr1.next
            curr1.next = prev
            prev = curr1
            curr1 = next
        
        right, left = head, prev

        while left:
            next1, next2 = right.next, left.next
            right.next = left
            left.next = next1
            right, left = next1, next2
            


        