recipes = []

def binary_search(recipes, target, low, high):

    # Base case
    if low > high:
        return -1

    mid = (low + high) // 2

    if recipes[mid] == target:
        return mid

    elif target < recipes[mid]:
        return binary_search(recipes, target, low, mid - 1)

    else:
        return binary_search(recipes, target, mid + 1, high)


while True:
    print("\n--- Recipe Manager ---")
    print("1. Add Recipe")
    print("2. Sort Recipes")
    print("3. Search Recipe")
    print("4. Display Recipes")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        recipe = input("Enter recipe name: ").title()
        recipes.append(recipe)
        print("Recipe added successfully!")

    elif choice == "2":
        recipes.sort()
        print("Sorted Recipes:", recipes)

    elif choice == "3":
        recipes.sort()
        target = input("Enter recipe to search: ").title()

        result = binary_search(
            recipes, target, 0, len(recipes) - 1
        )

        if result != -1:
            print("Recipe found:", recipes[result])
        else:
            print("Recipe not found!")

    elif choice == "4":
        print("Available Recipes:", recipes)

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")