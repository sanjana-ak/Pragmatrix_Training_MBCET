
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


def swapNodes(head, a, b):
    if a == b:
        return head

    nodeA = None
    nodeB = None
    temp = head

    while temp:
        if temp.data == a:
            nodeA = temp
        if temp.data == b:
            nodeB = temp
        temp = temp.next

    if nodeA and nodeB:
        nodeA.data, nodeB.data = nodeB.data, nodeA.data

    return head


def display(head):
    while head:
        print(head.data, end=" ")
        head = head.next


arr = [101, 102, 105, 103, 104, 106]
a, b = 105, 106
head = None
for x in arr:
    head = insert(head, x)
head = reverse(head)
head = swapNodes(head, a, b)
display(head)


