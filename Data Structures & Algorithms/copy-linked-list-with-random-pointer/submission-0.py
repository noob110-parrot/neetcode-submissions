class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None

        # Pass 1: Interweave cloned nodes right after their originals
        curr = head
        while curr:
            copy = Node(curr.val, curr.next)
            curr.next = copy
            curr = copy.next

        # Pass 2: Wire up the random pointers for the cloned nodes
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next

        # Pass 3: Unweave into two separate lists
        curr = head
        copy_head = head.next
        while curr:
            copy = curr.next
            curr.next = copy.next           # Restore original list's next
            if copy.next:
                copy.next = copy.next.next  # Link cloned list's next
            curr = curr.next                # Advance to next original node

        return copy_head
        