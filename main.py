"""One-Line Recipe for the Perfect Pancakes - entry.

Prints the entry (191 characters).
"""

ENTRY = 'Whisk 2 cups flour, 2 tsp baking powder, 1 tsp soda, 2 tbsp sugar, salt, then 1.5 cups buttermilk, 2 eggs, melted butter; rest 10 minutes, fry medium-low, flip when bubbles pop and stay open.'


def main() -> None:
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
