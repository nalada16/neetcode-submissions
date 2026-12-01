# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head == None:
            return head

        prev = ListNode()
        prev = None
        while head.next != None:
            temp = ListNode()
            temp = head.next
            head.next = prev

            prev = head
            head = temp
        head.next = prev

        return head
        