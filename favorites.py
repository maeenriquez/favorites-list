import json
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
json_file = os.path.join(script_dir, "favorites.json")


def main():
    intro()
    while True:
        try:
            action = int(input("Choose from 1 to 5: "))
        except ValueError:
            print("Error! Invalid input. Please try again.")
        else:
            favorites = load_favorites()
            if action == 1:
                add_favorite(favorites)
                save_favorites(favorites)
            elif action == 2:
                show_favorites(favorites)
                remove_favorite(favorites)
                save_favorites(favorites)
            elif action == 3:
                show_favorites(favorites)
                update_favorite(favorites)
                save_favorites(favorites)
            elif action == 4:
                show_favorites(favorites)
            elif action == 5:
                break
            else:
                print("Error! Please enter a valid input.")


def intro():
    print("=== Favorites Manager ===")
    print("1. Add favorite")
    print("2. Remove favorite")
    print("3. Update favorite")
    print("4. Show favorite")
    print("5. Exit")


# Load the favorites file if it exists, return an empty list if not or if an error occurred
def load_favorites():
    if not os.path.exists(json_file):
        return []
    try:
        with open(json_file) as file:
            return json.load(file)
    except:
        return []


def add_favorite(favorites):
    fav = input("Enter favorite to add: ").strip()
    if not fav:
        print("Error! You did not enter a favorite. Please try again.")
        return
    elif fav in favorites:
        print(f"Error! {fav} already on the list. Please try again.")
    else:
        favorites.append(fav.capitalize())
        print(f"Added {fav} in your favorites list.")


def remove_favorite(favorites):
    fav = input("Enter favorite to remove: ").strip().capitalize()
    if fav not in favorites:
        print(f"Error! {fav} is not on the list. Please try again.")
    else:
        index = favorites.index(fav)
        favorites.pop(index)


def update_favorite(favorites):
    try:
        fav_num = int(input("Enter the number of favorite you want to update: "))
    except ValueError:
        print("Error! Invalid input. Please try again.")
        return
    else:
        if fav_num <= 0 or fav_num > len(favorites):
            print("Error. Invalid input. Please try again.")
            return
        fav = input("Enter the updated favorite: ").strip()
        if not fav:
            print("Error! No favorite inputted. Please try again.")
        else:
            favorites[fav_num - 1] = fav


def save_favorites(favorites):
    with open(json_file, "w") as file:
        json.dump(favorites, file, indent=2)


def show_favorites(favorites):
    if favorites:
        for i, fav in enumerate(favorites, start=1):
            print(f"{i}. {fav}")
    else:
        print("No favorites yet.")

        
if __name__ == "__main__":
    main()