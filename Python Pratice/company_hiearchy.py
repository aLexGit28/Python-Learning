from collections import deque

class Node:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


# Create company hierarchy
root = Node("CEO")

root.left = Node("Manager 1")
root.right = Node("Manager 2")

root.left.left = Node("Team Lead")
root.left.right = Node("Senior Dev")


# Level-order traversal
def level_order(root):
    queue = deque([root])

    while queue:
        current = queue.popleft()
        print(current.name)

        if current.left:
            queue.append(current.left)

        if current.right:
            queue.append(current.right)


level_order(root)