# Author: Chianne Mason
# Save the Princess, save the world!
# IT-140 Project Two: Text-Based Adventure Game


def show_instructions():
    """Print the game title, objective, and valid player commands."""
    print("Save the Princess, save the world!")
    print("Collect all 12 diamonds before entering the Dungeon to trap the Zombie and rescue Princess Nya.")
    print("Enter the Dungeon too early and the Zombie gets you!")
    print("Move commands: go South, go North, go East, go West")
    print("Add to Inventory: get 'item name'\n")


def show_status(current_room, inventory, rooms):
    """Display the player's current room, inventory, and any visible item in the room."""
    print("You are in the " + current_room)
    print("Inventory:", inventory)

    # Check if there is an item in the current room
    if "item" in rooms[current_room] and rooms[current_room]["item"] is not None:
        print("You see a " + rooms[current_room]["item"])

    print("---------------------------")


def main():
    """Run the main gameplay loop for Save the Princess, save the world!"""
    # Dictionary linking rooms to each other and assigning one item per room
    # Start room (Main Entrance) has no item; Dungeon contains the villain (Zombie)
    rooms = {
        "Main Entrance":  {"North": "Foyer", "South": "Driveway"},
        "Foyer":          {"South": "Main Entrance", "North": "Master Bedroom",
                           "West": "Pantry", "East": "Patio", "item": "Diamond"},
        "Master Bedroom": {"South": "Foyer", "North": "Balcony", "West": "Closet",
                           "item": "Diamond"},
        "Balcony":        {"South": "Master Bedroom", "item": "Diamond"},
        "Closet":         {"East": "Master Bedroom", "item": "Diamond"},
        "Pantry":         {"East": "Foyer", "North": "Dungeon", "item": "Diamond"},
        "Dungeon":        {"South": "Pantry", "item": "Zombie"},
        "Patio":          {"West": "Foyer", "North": "Pool House", "East": "Backyard",
                           "item": "Diamond"},
        "Pool House":     {"South": "Patio", "item": "Diamond"},
        "Backyard":       {"West": "Patio", "South": "Garage", "item": "Diamond"},
        "Garage":         {"North": "Backyard", "West": "Driveway", "item": "Diamond"},
        "Driveway":       {"North": "Main Entrance", "East": "Garage",
                           "South": "Courtyard", "item": "Diamond"},
        "Courtyard":      {"North": "Driveway", "West": "Garden", "item": "Diamond"},
        "Garden":         {"East": "Courtyard", "item": "Diamond"},
    }

    current_room = "Main Entrance"
    inventory = []
    total_diamonds = 12

    show_instructions()

    # Main gameplay loop
    while True:
        show_status(current_room, inventory, rooms)

        # Check win or loss condition when entering the Dungeon (villain room)
        if current_room == "Dungeon":
            if len(inventory) == total_diamonds:
                print("Queen Chi traps the Zombie in a cage and rescues Princess Nya!")
                print("Congratulations! You have collected all 12 diamonds and defeated the Zombie!")
                print("The world is saved. Thanks for playing the game. Hope you enjoyed it.")
            else:
                print("You entered the Dungeon without all 12 diamonds!")
                print("BRAAAINS... GAME OVER! Thanks for playing the game. Hope you enjoyed it.")
            break

        # Prompt player for their next move
        move = input("Enter your move: ").strip()
        parts = move.split(" ", 1)

        if len(parts) < 2:
            print("Invalid input! Please enter a valid command (e.g., 'go North' or 'get Diamond').\n")
            continue

        command = parts[0].lower()
        target = parts[1].strip()

        # Handle movement commands
        if command == "go":
            direction = target.title()
            if direction in ["North", "South", "East", "West"]:
                if direction in rooms[current_room]:
                    current_room = rooms[current_room][direction]
                    print()
                else:
                    print("You can't go that way!\n")
            else:
                print("Invalid direction! Use North, South, East, or West.\n")

        # Handle item collection commands
        elif command == "get":
            room_item = rooms[current_room].get("item")
            if room_item is not None and target.lower() == room_item.lower():
                inventory.append(room_item)
                rooms[current_room]["item"] = None
                print(room_item + " retrieved!\n")
            else:
                print("Can't get " + target + "!\n")

        # Handle any other invalid commands
        else:
            print("Invalid input! Use 'go <direction>' or 'get <item>'.\n")


if __name__ == "__main__":
    main()
