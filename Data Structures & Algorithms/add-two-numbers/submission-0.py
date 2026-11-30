# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        # we go through l1, add it to an array, reverse it, getting us the actual number
        num1 = []
        while l1:
            num1.append(l1.val)
            l1 = l1.next
        num2 = []
        while l2:
            num2.append(l2.val)
            l2 = l2.next

        num1.reverse()
        num2.reverse()
        sum = int("".join(map(str, num1))) + int("".join(map(str, num2)))
        #create a mock LL and then we add the values from the back to the front.
        dummy = ListNode()
        h = dummy
        for num in str(sum)[::-1]:
            newNode = ListNode(num)
            dummy.next = newNode
            dummy = dummy.next
        return h.next





