# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        counter = 0
        h = []
        dummy = ListNode()
        head = dummy
        #we would put (value, counter, node) -> value to differentiate, counter for secondary differentiation
        for node in lists:
            while node:
                heapq.heappush(h, (node.val, counter, node))
                counter += 1
                node = node.next
                
        
        for x in range(len(h)):
            node = heapq.heappop(h)
            head.next = node[2]
            head = head.next

        return dummy.next



