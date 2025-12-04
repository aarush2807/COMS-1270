# Aarush Pathuri 10-02-2025
# Lab Week 4 - Interactive adventure story
# This script creates an interactive story using if statements to control narrative flow

def main():
    print("Welcome to the Adventure Story!")
    print("By: Aarush Pathuri")
    print()
    
    print("You find yourself in a spooky mansion with three hallways ahead of you.")
    choice1 = input("Do you want to go [left], [right], or [forward]?: ")
    
    if choice1 == "left":
        print("You walk down the left hallway and come across a locked door.")
        choice2 = input("Do you want to [break] down the door, or [find] another way?: ")
        
        if choice2 == "break":
            print("You break down the door and step inside - only to find that it's a Sathvik in a spooky library!")
            choice3 = input("Do you want to go [back], or [explore] the library?: ")
            
            if choice3 == "explore":
                print("You have found a secret treasure map! Surely it will be worth something to someone!")
                choice4 = input("Do you want to go [back], or [look] over the map?: ")
                
                if choice4 == "back":
                    print("You have returned to the entrance and left the spooky mansion.")
                    print("Yay, you won the game!")
                elif choice4 == "look":
                    print("As you examine the map, you realize it leads to a treasure in the basement!")
                    print("You found the hidden treasure and became rich! You won!")
                else:
                    print("You hesitate too long and a ghost appears! Game over!")
                    
            elif choice3 == "back":
                print("You return to the entrance, but the door has mysteriously locked behind you!")
                print("You are trapped forever! Game over!")
            else:
                print("You stand there confused and a bookshelf falls on you! Game over!")
                
        elif choice2 == "find":
            print("You search around and find a hidden key under a dusty mat.")
            print("You unlock the door and discover Ethan Pham! You won!")
        else:
            print("While you hesitate, the door creaks open by itself. Too scary! You run away!")
            
    elif choice1 == "right":
        print("You walk down the right hallway and find a staircase going up and down.")
        choice2 = input("Do you want to go [up] the stairs or go [down] to the basement?: ")
        
        if choice2 == "up":
            print("You climb up and find an attic with old paintings.")
            print("One painting has glowing eyes that follow you. You found a magic portal!")
            print("You step through and escape to a beautiful meadow! You won!")
        elif choice2 == "down":
            print("You go down to the basement and find a monster sleeping.")
            print("You try to sneak past but step on a creaky board. The monster wakes up!")
            print("Game over!")
        else:
            print("You can't decide and stand there until morning. The mansion disappears!")
            
    elif choice1 == "forward":
        print("You walk straight ahead and find the mansion's main room with a grand piano.")
        choice2 = input("Do you want to [play] the piano or [ignore] it?: ")
        
        if choice2 == "play":
            print("You play a beautiful melody and all the ghosts in the mansion start dancing!")
            print("They are so happy they give you a bag of gold and let you leave! You won!")
        elif choice2 == "ignore":
            print("You ignore the piano and walk to the back door.")
            print("You easily walk out of the mansion. That was anticlimactic, but you're safe!")
        else:
            print("You touch the piano keys accidentally and play a terrible note!")
            print("The ghosts are angry at the bad music! Game over!")
            
    else:
        print("You stand there confused and the mansion disappears around you!")
        print("You find yourself back where you started. Try again!")


if __name__ == "__main__":
    main()
