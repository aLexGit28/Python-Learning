def binary_search(letters, target):
    low = 0
    high = len(letters) - 1

    while low <= high:
        mid = (low + high) // 2

        if letters[mid] == target:
            return "Exists"

        elif letters[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return "Not Found"


word = input("Enter a word: ")
target = input("Enter a letter to search: ")

letters = sorted(word)

print("Sorted letters:", letters)
print(binary_search(letters, target))