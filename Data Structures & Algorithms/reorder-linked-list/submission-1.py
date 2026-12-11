# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        
        second = slow.next # start of seocnd half
        slow.next = None # cut off the first half
        prev = None

    # Reversing the second half
        while second:
            secondNext = second.next
            second.next = prev
            prev = second
            second = secondNext
        
        start, second = head,prev
        while second:
            tmp1,tmp2 = start.next,second.next
            start.next = second
            second.next = tmp1
            start, second = tmp1,tmp2

        


        



        
