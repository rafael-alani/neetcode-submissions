# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head: Optional[ListNode] = ListNode()
        curr = head

        while list1 and list2:
            if list1.val < list2.val:
                head.next = list1
                list1 = list1.next
            else:
                head.next = list2
                list2 = list2.next
            head = head.next

        head.next = list1 or list2 # if list1 != none retunr that, if not eval 2nd part
        ## fast-forward the reminder
        # while list1:
        #     head.next = list1
        #     list1 = list1.next
        #     head = head.next

        # while list2:
        #     head.next = list2
        #     list2 = list2.next
        #     head = head.next

        return curr.next