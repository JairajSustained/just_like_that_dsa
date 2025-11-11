from typing import Optional


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def middleNode(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # First, count the number of nodes
        counter = 0
        curr = head
        while curr:
            curr = curr.next
            counter += 1

        # Find the middle node
        middle = counter // 2
        curr = head
        for _ in range(middle):
            curr = curr.next

        return curr


def print_list(head: Optional[ListNode]) -> list:
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


# Helper function to create a linked list from a Python list
def create_linked_list(values):
    if not values:
        return None

    head = ListNode(values[0])
    current = head

    for value in values[1:]:
        current.next = ListNode(value)
        current = current.next

    return head


# Example usage
if __name__ == "__main__":
    # Create a linked list from a Python list
    values = [1, 2, 3, 4, 5]
    linked_list = create_linked_list(values)

    # Create a Solution object and call the middleNode method
    solution = Solution()
    middle_node = solution.middleNode(linked_list)

    # Print the original list
    print("Original list:", print_list(linked_list))

    # Print the middle node and the rest of the list from the middle node
    print("Middle node value:", middle_node.val)
    print("List from middle node:", print_list(middle_node))

    # Example with an even number of nodes
    values2 = [1, 2, 3, 4, 5, 6]
    linked_list2 = create_linked_list(values2)
    middle_node2 = solution.middleNode(linked_list2)

    print("\nOriginal list (even length):", print_list(linked_list2))
    print("Middle node value:", middle_node2.val)
    print("List from middle node:", print_list(middle_node2))
