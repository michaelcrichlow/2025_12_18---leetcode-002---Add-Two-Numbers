# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)   # dummy head to simplify result building
        current = dummy
        carry = 0

        # Traverse both lists until both are None and no carry remains
        while l1 is not None or l2 is not None or carry > 0:
            # Get values from current nodes (or 0 if list ended)
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            # Sum with carry
            total = x + y + carry
            carry = total // 10   # update carry
            digit = total % 10    # digit for this node

            # Create new node and attach
            current.next = ListNode(digit)
            current = current.next

            # Advance l1 and l2
            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next   # skip dummy head
