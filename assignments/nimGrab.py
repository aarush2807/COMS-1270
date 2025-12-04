# Aarush Pathuri 10-10-2025
# Assignment #3
# This is the classic game of NIM aka NIMGRAB!
# Players take turns removing items, trying to avoid taking the last one.

import random

def main():
    print("NIMGRAB!")
    print("By: Aarush Pathuri")
    print("[COM S 1270]")
    
    while True:
        print("Do you want to [p]lay, read the [r]ules, or [q]uit?: ")
        choice = input()
        
        if choice == "p":
            play_game()
        elif choice == "r":
            show_rules()
        elif choice == "q":
            print("Goodbye!")
            break

def show_rules():
    print("1. Start with 20-25 items in a row")
    print("2. Players take turns removing 1-3 items")
    print("3. Cannot take more items than are available")
    print("4. Cannot take 0 items")
    print("5. Player who takes the LAST item LOSES!")

def display_items(count):
    print("Items left:", count)
    items = ""
    for i in range(count):
        items = items + "| "
    print(items)

def computer_turn(items_left, min_take, max_take):
    if items_left <= max_take:
        if items_left == 1:
            return 1 
        elif items_left == 2:
            return 1 
        elif items_left == 3:
            return 2 
        else:
            return items_left - 1
    else:
        return random.randint(min_take, max_take)

def play_game():    
    items_left = random.randint(20, 25)
    min_take = 1
    max_take = 3
    
    print("Do you want to play against [h]uman or [c]omputer?: ")
    mode = input()
    while mode != "h" and mode != "c":
        print("Do you want to play against [h]uman or [c]omputer?: ")
        mode = input()
    
    if mode == "h":
        print("Player 1 goes first!")
        current_player = 1
    else:
        print("Human goes first!")
        current_player = "human"
    
    print("Items per turn: 1 to", max_take)
    print("")
    

    while items_left > 0:
        display_items(items_left)
        
        if mode == "c" and current_player == "computer":
            take = computer_turn(items_left, min_take, max_take)
            print("Computer takes:", take)
            items_left = items_left - take
            current_player = "human"
            
            if items_left == 0:
                print("Computer took the last item. Human wins!")
                break
        else:
            if mode == "h":
                if current_player == 1:
                    print("Player 1's turn")
                else:
                    print("Player 2's turn")
            else:
                print("Your turn")
            
            print("How many items do you want to take [1-3]?: ")
            take = input()
            
            try:
                take = int(take)
            except:
                take = -1  
            
            while take < min_take or take > max_take or take > items_left:
                print("ERROR: Invalid choice. Please choose again.")
                print("How many items do you want to take [1-3]?: ")
                take = input()
                try:
                    take = int(take)
                except:
                    take = -1
            
            items_left = items_left - take
            
            if items_left == 0:
                if mode == "h":
                    if current_player == 1:
                        print("Player 1 took the last item. Player 2 wins!")
                    else:
                        print("Player 2 took the last item. Player 1 wins!")
                else:
                    print("You took the last item. Computer wins!")
                break
            
            if mode == "h":
                if current_player == 1:
                    current_player = 2
                else:
                    current_player = 1
            else:
                current_player = "computer"
        
        print("")
if __name__ == "__main__":
    main()
