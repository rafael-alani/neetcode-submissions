# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head or not head.next:
            return

        len = 1
        curr = head.next
        while curr:
            curr = curr.next
            len += 1

        curr = head
        for idx in range((len - 1) // 2):
            curr = curr.next
        
        half = curr.next
        curr.next = None

        prev = None
        while half:
            temp = half.next
            half.next = prev
            prev = half
            half = temp


        first, half = head, prev
        while first and half:
            next1, next2 = first.next, half.next
            first.next, half.next = half, next1
            

            first, half = next1, next2

        # if half:
        #     first.next = half
        # for idx in range(len // 2):
        #     next = head.next 
        #     head.next = half
        #     next2 = half.next
        #     half.next 


        
