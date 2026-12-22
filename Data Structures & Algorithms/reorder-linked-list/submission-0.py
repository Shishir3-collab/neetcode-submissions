# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # pehla phir akhri 
        s = f = head 
        
        while f and f.next:
            s = s.next 
            f = f.next.next 

        # next value save garna lai 

        temp = s.next

        # list futauna lai
        s.next = None

        prev = None 
        curr = temp 

        while curr:
            nxt = curr.next 
            curr.next = prev 
            prev = curr
            curr = nxt
        
        first = head
        second = prev
        # step 3
        while first and second:
            nxt1 = first.next
            nxt2 = second.next
            first.next = second 
            second.next = nxt1

            first = nxt1
            second = nxt2








         



        