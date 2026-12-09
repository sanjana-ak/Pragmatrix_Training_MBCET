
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


def hasCycle(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


# Predefined Input
arr = [3, 2, 0, -4]
pos = 1

# Create Linked List
head = None
nodes = []

for x in arr:
    head = insert(head, x)
    temp = head
    while temp.next:
        temp = temp.next
    nodes.append(temp)

# Create Cycle
if pos != -1:
    nodes[-1].next = nodes[pos]

# Function Call
print(hasCycle(head))
