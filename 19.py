from linked_list_helper_methods import ListNode, create_linked_list, print_linked_list
from typing import Optional


class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        result = ListNode()
        curr = head
        result.next = head
        length = 0
        while curr:
            curr = curr.next
            length = length + 1
        curr = head
        for _ in range(n):
            if _ != length - n:
                curr = curr.next
            else:
                curr.next = curr.next.next
        return head


s = Solution()
print_linked_list(s.removeNthFromEnd(create_linked_list([1, 2, 3, 4, 5]), 2))
