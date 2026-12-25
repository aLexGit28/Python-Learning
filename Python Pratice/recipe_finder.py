# Recursive search function
def search_recipe(recipes, name, index=0):

    # Base case: Recipe not found
    if index == len(recipes):
        return None

    # Check current recipe
    if recipes[index]["name"].lower() == name.lower():
        return recipes[index]

    # Recursive call
    return search_recipe(recipes, name, index + 1)


recipes = []

n = int(input("How many recipes to add? "))

# Add recipes
for i in range(n):
    name = input("Recipe name: ")
    difficulty = input("Difficulty (Easy/Medium/Hard): ")

    recipes.append({
        "name": name,
        "difficulty": difficulty
    })

# Sort recipes alphabetically
recipes.sort(key=lambda x: x["name"].lower())

# Display recipes
print("\nAll Recipes (sorted):")

for recipe in recipes:
    print(recipe["name"], "-", recipe["difficulty"])

# Search for a recipe
name = input("\nSearch recipe: ")

result = search_recipe(recipes, name)

if result:
    print("Found:", result)
else:
    print("Recipe not found!")