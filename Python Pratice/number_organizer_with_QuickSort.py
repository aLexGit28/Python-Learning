
def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x % 2 < pivot % 2]
    middle = [x for x in arr if x % 2 == pivot % 2]
    right = [x for x in arr if x % 2 > pivot % 2]

    return quick_sort(left) + middle + quick_sort(right)


numbers = []

for i in range(5):
    num = int(input("Num: "))
    numbers.append(num)

print("Even→Odd Sorted:", quick_sort(numbers))
