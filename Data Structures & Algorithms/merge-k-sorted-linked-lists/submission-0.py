# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
import heapq
from itertools import count
class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # looping over the lists n * m * (n *logn) work, chopped as m is the lenght of the largest list
        # or
        # first looop you sort the first n (taking k candidates would also chop)
        # or
        # using a heap, when taking out of a minHeap just push the new value, log(n) push log(n) retrieval, O(n) construction

        heap = []
        counter = count()
        for l in lists:
            if l:
                heapq.heappush(heap, (l.val, next(counter), l))

        res = dummy = ListNode()
        while heap:
            min = heapq.heappop(heap)[2]
            res.next = min
            res = res.next
            if min.next:
                heapq.heappush(heap, (min.next.val, next(counter), min.next))
        
        return dummy.next