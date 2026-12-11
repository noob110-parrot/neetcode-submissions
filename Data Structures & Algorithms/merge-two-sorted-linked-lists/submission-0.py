# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        arr = []
        temp = list1
        while temp != None:
            arr.append(temp.val)
            temp = temp.next
        temp2 = list2
        while temp2 != None:
            arr.append(temp2.val)
            temp2 = temp2.next
        arr.sort()
        dummy = ListNode(0)
        new = dummy
        for i in arr:
            new.next = ListNode(i)
            new = new.next
        return dummy.next




        
        