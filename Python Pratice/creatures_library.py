def binary_search(animals, target):
    low = 0
    high = len(animals) - 1

    while low <= high:
        mid = (low + high) // 2

        print(f"Step {low}-{high}: Checking element at index {mid}: {animals[mid]}")

        if animals[mid] == target:
            return mid

        elif animals[mid] < target:
            print(f"Step {low}-{high}: {target} is larger than {animals[mid]}, searching in the right half.")
            low = mid + 1

        else:
            print(f"Step {low}-{high}: {target} is smaller than {animals[mid]}, searching in the left half.")
            high = mid - 1

    return -1


animals = ["dog", "elephant", "cat", "alligator", "buffalo"]

animals.sort()

target = "elephant"

print(f"Searching for {target} in the list: {animals}\n")

result = binary_search(animals, target)

if result == -1:
    print(f"\n{target} not found")
else:
    print(f"\n{target} found at index {result}")