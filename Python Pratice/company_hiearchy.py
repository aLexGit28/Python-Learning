from collections import deque

class Node:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


# Create company hierarchy
root = Node("CEO")

root.left = Node("Manager 1") # type: ignore
root.right = Node("Manager 2") # type: ignore

root.left.left = Node("Team Lead") # type: ignore
root.left.right = Node("Senior Dev") # type: ignore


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