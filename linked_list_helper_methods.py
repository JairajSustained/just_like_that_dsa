from typing import Optional, List


class ListNode:
    """Definition for singly-linked list."""

    def __init__(self, val=None, next=None):
        self.val = val
        self.next = next


def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """
    Create a linked list from a Python list of values.

    Args:
        values: List of integers to create nodes from

    Returns:
        Head of the created linked list
    """
    if not values:
        return None

    head = ListNode(values[0])
    current = head

    for value in values[1:]:
        current.next = ListNode(value)
        current = current.next

    return head


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    """
    Convert a linked list to a Python list.

    Args:
        head: Head of the linked list

    Returns:
        List of values from the linked list
    """
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def print_linked_list(head: Optional[ListNode]) -> None:
    """
    Print a linked list in a readable format.

    Args:
        head: Head of the linked list
    """
    values = linked_list_to_list(head)
    print(" -> ".join(map(str, values)))


def get_length(head: Optional[ListNode]) -> int:
    """
    Get the length of a linked list.

    Args:
        head: Head of the linked list

    Returns:
        Length of the linked list
    """
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count


def compare_linked_lists(head1: Optional[ListNode], head2: Optional[ListNode]) -> bool:
    """
    Compare two linked lists for equality.

    Args:
        head1: Head of the first linked list
        head2: Head of the second linked list

    Returns:
        True if the linked lists are equal, False otherwise
    """
    current1 = head1
    current2 = head2

    while current1 and current2:
        if current1.val != current2.val:
            return False
        current1 = current1.next
        current2 = current2.next

    # If one list is longer than the other
    return current1 is None and current2 is None


def get_node_at_position(head: Optional[ListNode], position: int) -> Optional[ListNode]:
    """
    Get the node at a specific position in the linked list.

    Args:
        head: Head of the linked list
        position: Zero-based position of the node to retrieve

    Returns:
        Node at the specified position, or None if position is out of bounds
    """
    current = head
    for _ in range(position):
        if current is None:
            return None
        current = current.next
    return current
