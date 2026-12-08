"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}

# Set the player's starting room
current_room = "Great Hall"

# Gameplay loop continues until the player enters the 'exit' room
while current_room != "exit":
    # Display the current room
    print("You are in the", current_room)
    
    # Prompt the player for a command and standardize input to lowercase
    command = input("Enter your move (go north/south/east/west) or 'exit': ").strip().lower()
    
    # Split the command into words to separate 'go' from the direction
    command_parts = command.split()
    
    # Check if the player wants to exit the game
    if command == "exit":
        current_room = "exit"
        print("Thanks for playing!")
        
    # Check for a valid two-word movement command starting with 'go'
    elif len(command_parts) == 2 and command_parts[0] == "go":
        direction = command_parts[1]
        
        # Verify the direction is valid from the current room
        if direction in rooms[current_room]:
            current_room = rooms[current_room][direction]
        else:
            print("You can't go that way!")
            
    # Handle any other invalid commands
    else:
        print("Invalid command. Please enter 'go [direction]' or 'exit'.")

