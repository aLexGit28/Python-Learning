class Node:
    def __init__(self, price):
        self.price = price
        self.left = None
        self.right = None


def insert(root, price):
    if root is None:
        return Node(price)

    if price < root.price:
        root.left = insert(root.left, price)
    else:
        root.right = insert(root.right, price)

    return root


def find_min(root):
    if root is None:
        return None

    if root.left is None:
        return root.price

    return find_min(root.left)


prices = [500, 300, 700, 200, 400, 600, 800]

root = None

for price in prices:
    root = insert(root, price)

print("Cheapest product:", find_min(root))