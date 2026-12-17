# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head is None or head.next is None:
            return head

        prev = head
        curr = head.next

        while curr.next:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
            
        # flip last
        curr.next = prev
        # flip prev head to none
        head.next = None

        return curr