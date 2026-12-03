# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        node_num = 0
        min_heap = []
        for list_num, linked_list in enumerate(lists):
            h = linked_list
            while h:
                heapq.heappush(min_heap, (h.val, node_num, h))
                node_num += 1
                h = h.next
        
        h = ListNode()
        dummy = h
        while min_heap:
            node_val, identifier, node = heapq.heappop(min_heap)
            h.next = node
            h = h.next
        return dummy.next
            

        