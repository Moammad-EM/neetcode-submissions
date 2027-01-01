# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        head_one, head_two = list1, list2
        head = ListNode()
        current = head
        
        while head_one and head_two:
            smaller = None

            if head_one.val <= head_two.val:
                smaller = head_one.val
                head_one = head_one.next

            elif head_two.val < head_one.val:
                smaller = head_two.val
                head_two = head_two.next
                
            new_node = ListNode(smaller)
            current.next = new_node
            current = new_node
        
        if head_one:
            current.next = head_one
        elif head_two:
            current.next = head_two
            
        return head.next
