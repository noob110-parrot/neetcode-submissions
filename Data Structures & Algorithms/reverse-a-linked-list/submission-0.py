# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev =  None
        current = head
        nex_t = head
        while current != None:
            nex_t = current.next
            current.next = prev
            prev = current
            current = nex_t
        return prev

        