
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def insert(head, data):
    newNode = Node(data)

    if head is None:
        return newNode

    temp = head
    while temp.next:
        temp = temp.next

    temp.next = newNode
    return head


def reverse(head):
    prev = None
    curr = head

    while curr:
        nextNode = curr.next
        curr.next = prev
        prev = curr
        curr = nextNode

    return prev


def display(head):
    while head:
        print(head.data, end=" ")
        head = head.next

arr = [1, 2, 3, 4, 5]

head = None
for x in arr:
    head = insert(head, x)

head = reverse(head)

display(head)
