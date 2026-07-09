def display_menu():
    print("FizzBuzz Game")
    print("===============")
    print("Press Enter to start the game...")
    input()
    
    #make a loop that counts through a range of numbers
    for loop in range(1, 101):
        number = int(input("Enter a number 1-100: "))
    if number < 1 or number > 100:
        print("Error: Please enter a number between 1 and 100.")
        return
    
     #if number is divisible by both 3 and 5 print "FizzBuzz"
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
        #if number is divisible by 3 print "Fizz"
    elif number % 3 == 0:
        print("Fizz")
        #if number is divisible by 5 print "Buzz"
    elif number % 5 == 0:
        print("Buzz")
        #if not divisible by 3 or 5 print the number
    else:
        print(number)
display_menu()