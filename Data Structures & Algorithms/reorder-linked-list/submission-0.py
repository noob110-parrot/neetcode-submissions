# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None: 
        fast , slow = head.next , head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        curr = slow.next
        prev = None
        slow.next = None 
        while curr:
            nex_t = curr.next
            curr.next = prev
            prev = curr
            curr = nex_t
        first, second = head ,prev
        while second:
            temp1,temp2 = first.next,second.next
            first.next = second
            second.next = temp1

            first,second = temp1 , temp2
