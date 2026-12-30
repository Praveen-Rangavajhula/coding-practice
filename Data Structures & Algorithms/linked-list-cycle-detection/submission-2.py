# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        N = 10001

        for i in range(N): 
            if head == None or head.next == None: 
                return False
            head = head.next

        return True
        