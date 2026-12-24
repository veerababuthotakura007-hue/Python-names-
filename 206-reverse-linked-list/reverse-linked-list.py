# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        List=[]
        temp=head
        while temp!=None:
            List.append(temp.val)
            temp=temp.next
        temp=head
        for i in range(len(List)-1,-1,-1):
            temp.val=List[i]
            temp=temp.next
        return head
    
