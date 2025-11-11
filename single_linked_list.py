class SinglyNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

    def __str__(self):
        return str(self.val)


head = SinglyNode(1)
A = SinglyNode(3)
head.next = A
B = SinglyNode(5)
A.next = B
C = SinglyNode(7)
B.next = C


# Traverse the list - O(n)

cur = head
while cur:
    print(cur)
    cur = cur.next


def display(head):
    curr = head
    elements = []
    while curr:
        elements.append(curr.val)
        curr = curr.next
    print(elements)


print("Display")
display(B)


def search(head, value):
    curr = head
    while curr:
        if curr.val == value:
            return True
        curr = curr.next
    return False


print(search(head, 7))


class DoublyNode:
    def __init__(self, val, next=None, prev=None):
        self.val = val
        self.next = next
        self.prev = prev

    def __str__(self):
        return str(self.val)


head = tail = DoublyNode(1)
print(tail)


# Display - O(n)
def display(head):
    curr = head
    elements = []
    while curr:
        elements.append(str(curr.val))
        curr = curr.next
    print(" <-> ".join(elements))


display(head)


# Insert at beginning - O(1)
def insert_at_beginning(head, tail, val):
    new_node = DoublyNode(val, next=head)
    head.prev = new_node
    return new_node, tail


head, tail = insert_at_beginning(head, tail, 3)
display(head)


# Insert at end - O(1)
def insert_at_end(head, tail, val):
    new_node = DoublyNode(val, prev=tail)
    tail.next = new_node
    return head, new_node


head, tail = insert_at_end(head, tail, 7)
display(head)
