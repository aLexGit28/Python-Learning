class Car:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.left = None
        self.right = None


class CarBST:
    def __init__(self):
        self.root = None                      # Hint 1: empty BST

    def add(self, name, price):               # Hint 4
        self.root = self._add(self.root, name, price)

    def _add(self, node, name, price):
        if node is None:                      # Hint 5: empty spot -> new Car node
            return Car(name, price)
        if name < node.name:                  # Hints 6-7: smaller -> left
            node.left = self._add(node.left, name, price)
        elif name > node.name:                # Hint 8: larger -> right
            node.right = self._add(node.right, name, price)
        else:
            node.price = price                # duplicate name: update price
        return node

    def search(self, name):                   # Hint 10: start from root
        return self._search(self.root, name)

    def _search(self, node, name):
        if node is None:                      # Hint 11: empty -> None
            return None
        if name == node.name:                 # Hint 12: match -> return node
            return node
        if name < node.name:
            return self._search(node.left, name)
        return self._search(node.right, name)


def main():
    bst = CarBST()
    n = int(input("Enter number of car models: "))   # Hint 2
    for _ in range(n):                                # Hint 3
        name = input("Enter car model name: ").strip()
        price = float(input("Enter price: "))
        bst.add(name, price)

    query = input("Enter model name to search: ").strip()  # Hint 9
    result = bst.search(query)
    if result:
        print(f"Price of {result.name}: {result.price}")
    else:
        print("Car model not found")


if __name__ == "__main__":
    main()