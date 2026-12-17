class Account:
    def __init__(self, number, name, balance):
        self.number = number
        self.name = name
        self.balance = balance
        self.left = None
        self.right = None


# Insert account into BST
def insert(root, account):
    if root is None:
        return account

    if account.number < root.number:
        root.left = insert(root.left, account)
    elif account.number > root.number:
        root.right = insert(root.right, account)

    return root


# Search account
def search(root, number):
    if root is None or root.number == number:
        return root

    if number < root.number:
        return search(root.left, number)

    return search(root.right, number)


# Main program
root = None
queue = []

n = int(input("Number of accounts: "))

for i in range(n):
    number = int(input("Account number: "))
    name = input("Name: ")
    balance = float(input("Balance: "))

    root = insert(root, Account(number, name, balance))

number = int(input("\nEnter account number to search: "))
account = search(root, number)

if account:
    print(f"Account found: {account.name}, Balance: {account.balance}")
    queue.append(f"Accessed account {number}")
else:
    print("Account not found")

print("Transaction queue:", queue)