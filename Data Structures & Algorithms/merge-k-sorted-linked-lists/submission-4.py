# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        def merge_2_lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
            dummy = ListNode()
            curr = dummy
            while list1 and list2:
                if list1.val < list2.val:
                    curr.next = list1
                    list1 = list1.next
                else:
                    curr.next = list2
                    list2 = list2.next
                curr = curr.next
            curr.next = list1 if list1 else list2
            return dummy.next
        
        while len(lists) > 1:
            merged_lists = []
            for i in range(0, len(lists), 2):
                merged_lists.append(
                    merge_2_lists(
                        lists[i],
                        lists[i + 1] if i + 1 < len(lists) else None
                    )
                )
            lists = merged_lists
        return lists[0] if lists else None
