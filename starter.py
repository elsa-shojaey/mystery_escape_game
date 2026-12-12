def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()


def play_room():
    has_key = False
    score = 0

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")

        choice = input("Choose 1, 2, or 3: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("Congratulations! You escaped!")
                score += 50 
                print("your score: ", score)
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True
                score += 20
                print("You got 20 points!")

        elif choice == "3":
            print()
            print("The window is too high to reach.")

        else:
            print()
            print("Please enter 1, 2, or 3.")


def main():
    show_intro()
    play_room()


main()