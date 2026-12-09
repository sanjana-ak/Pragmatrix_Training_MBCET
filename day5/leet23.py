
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


def mergeKLists(lists):
    arr = []

    for head in lists:
        while head:
            arr.append(head.data)
            head = head.next

    arr.sort()

    head = None
    for x in arr:
        head = insert(head, x)

    return head


def display(head):
    while head:
        print(head.data, end=" ")
        head = head.next


lists = [[1, 4, 5], [1, 3, 4], [2, 6]]

heads = []

for lst in lists:
    head = None
    for x in lst:
        head = insert(head, x)
    heads.append(head)

result = mergeKLists(heads)

display(result)
