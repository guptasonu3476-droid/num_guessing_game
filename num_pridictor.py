import random

b = random.randint(1, 100)
tries = 0

while 'true':
    a = int(input("Enter a number between 1 to 100: "))
    tries += 1
    if b == a:
        print("You guessed it!")
        print("Number of tries:", tries)
        break 
        
    
    elif b < a:
        print("Too high ! guess lower number")
    elif b > a:
        print("Too low! guess higher number")   
    
  