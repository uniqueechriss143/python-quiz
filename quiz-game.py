score = 0

while True:
    print("Welcome to Quiz Bee")
    start_quiz = input("Do you want to start the quiz? (y/n): ").lower()

    if start_quiz == "n":
        print("Goodbye!")
        break
    elif start_quiz != "y":
        print("Invalid input")
        continue

    score = 0

    name = input("Enter your name: ")
    print("Welcome " + name)

    print("\nMultiple Choice Quiz\n")

    print("Question 1: What file extension is used for Python files?")
    print("A. .py")
    print("B. .java")
    print("C. .cpp")
    print("D. .html")

    answer = input("Your answer: ").lower()

    if answer == "a":
        print("Correct!")
        score += 1
    else:
        print("Incorrect")

    print("\nQuestion 2: What does IDE stand for?")
    print("A. Integrated Development Environment")
    print("B. Internet Data Execution")
    print("C. Internal Development Engine")
    print("D. Integrated Driver Emulator")

    answer = input("Your answer: ").lower()

    if answer == "a":
        print("Correct!")
        score += 1
    else:
        print("Incorrect")

    print("\nQuestion 3: What keyword is used to define a function in Python?")
    print("A. func")
    print("B. define")
    print("C. def")
    print("D. function")

    answer = input("Your answer: ").lower()

    if answer == "c":
        print("Correct!")
        score += 1
    else:
        print("Incorrect")

    print("\nQuestion 4: What data type is 3.14?")
    print("A. int")
    print("B. float")
    print("C. string")
    print("D. bool")

    answer = input("Your answer: ").lower()

    if answer == "b":
        print("Correct!")
        score += 1
    else:
        print("Incorrect")

    print("\nFinal Score:", str(score), "/ 4")

    again = input("Play again? (y/n): ").lower()

    if again == "n":
        print("Thanks for playing!")
        break