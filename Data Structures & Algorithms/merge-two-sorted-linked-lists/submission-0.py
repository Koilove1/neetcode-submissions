# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Step 1: a fake starting node, so we have something to attach to
        dummy = ListNode()
        tail = dummy    # tail = the last node in our answer so far

        # Step 2: keep going while BOTH lists still have nodes
        while list1 and list2:

            # Step 3: attach the smaller front node
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next      # move forward in list1
            else:
                tail.next = list2
                list2 = list2.next

            # Step 4: move tail to the node we just attached
            tail = tail.next

        # Step 5: one list ran out, so attach what's left of the other
        if list1:
            tail.next = list1
        else:
            tail.next = list2

        # Step 6: skip the fake node and return the real first node
        return dummy.next