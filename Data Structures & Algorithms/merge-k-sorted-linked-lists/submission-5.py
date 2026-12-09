import itertools
import heapq
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        counter = itertools.count()
        heap = [
            (node.val, next(counter), node)
            for node in lists
            if node
        ]
        heapq.heapify(heap)

        dummy = ListNode()
        curr = dummy
        while heap:
            curr.next = heapq.heappop(heap)[2]
            curr = curr.next
            if (next_node := curr.next):
                heapq.heappush(heap, (next_node.val, next(counter), next_node))
        
        return dummy.next