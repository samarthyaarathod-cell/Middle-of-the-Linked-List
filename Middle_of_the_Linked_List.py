# Definition for singly-linked list node
class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None


# Function to find middle node
def middleNode(head):
    slow = head
    fast = head

    # Move fast by 2 steps and slow by 1 step
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow


# Function to print linked list from given node
def printList(node):
    while node:
        print(node.val, end=" ")
        node = node.next
    print()


# Creating linked list: 1 -> 2 -> 3 -> 4 -> 5
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)

# Find middle node
middle = middleNode(head)

# Print result from middle node
printList(middle)