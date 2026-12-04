# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # add the digit by num % 10 and carry = num //10
        dummy = ListNode(-1)
        curr = dummy
        carry = 0
        while l1 or l2 or carry:
            num1 = l1.val if l1 else 0
            num2 = l2.val if l2 else 0

            total = num1 + num2 + carry
            digit = total % 10 
            carry = total // 10 
            

            curr.next = ListNode(digit)
            
            
            if l1: 
                l1 = l1.next
            if l2:
                l2 = l2.next
            curr = curr.next 
        return dummy.next
        