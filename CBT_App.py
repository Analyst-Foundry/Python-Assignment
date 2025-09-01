'''
Mr David
all answers: b
python CBT_App.py
'''


print(f"\n{'='*45}")
print(f"{' SQI Scholarship Exam ':=^45}")
print(f"{'='*45}")


name= input("\nEnter your name: ").title()
Course= input("Enter your course: ").title()

icon= 'X'
score= 0
print(f'''\nWelcome!!!
{name}, {Course}.
Initial Score: {score} of 100.
\nYou have 10 minutes to complete this examination. Goodluck!!! ''')

start= input("\nType start to begin: ").strip().lower()

# Mathematics
if start.strip().lower()== "start":
    print(f"\n============== {Course} ==============")

    print('''\nQuestion 1: What is 15% of 200?
        a. 15
        b. 30
        c. 45
        d. 60
        ''')

    while True:
        answer = input("Enter answer (a-d): ").lower()
        if answer in ['a', 'b', 'c', 'd']:
            break
        print("Invalid input! Please enter a, b, c, or d\n")
    
    if answer == 'b':
        print("Correct!")
        score += 20
    else:
        print("Incorrect! The correct answer is b. 30")
    
    print(f"Current score: {score} of 100")


    print('''\nQuestion 2: Solve 3²

        a. 12
        b. 9
        c. 81
        d. 64
        ''')
    
    while True:
        answer = input("Enter answer (a-d): ").lower()
        if answer in ['a', 'b', 'c', 'd']:
            break
        print("Invalid input! Please enter a, b, c, or d\n")
    
    if answer == 'b':
        print("Correct!")
        score += 20
    else:
        print("Incorrect! The correct answer is b. 9")
    
    print(f"Current score: {score} of 100")


    print('''\nQuestion 3: If x+7=15, what is x?

        a. 6
        b. 8
        c. 22
        d. 9
        ''')
    
    while True:
        answer = input("Enter answer (a-d): ").lower()
        if answer in ['a', 'b', 'c', 'd']:
            break
        print("Invalid input! Please enter a, b, c, or d\n")
    
    if answer == 'b':
        print("Correct!")
        score += 20
    else:
        print("Incorrect! The correct answer is b. 8")
    
    print(f"Current score: {score} of 100")


    print('''\nQuestion 4: What is the area of a rectangle with length 8m and width 5m?

        a. 13 m²
        b. 40 m²
        c. 26 m²
        d. 35 m²
        ''')
    
    while True:
        answer = input("Enter answer (a-d): ").lower()
        if answer in ['a', 'b', 'c', 'd']:
            break
        print("Invalid input! Please enter a, b, c, or d\n")
    
    if answer == 'b':
        print("Correct!")
        score += 20
    else:
        print("Incorrect! The correct answer is b. 40 m²")
    
    print(f"Current score: {score} of 100")


    print('''\nQuestion 5: Simplify (2/3 × 9/4)

        a. 2/3
        b. 3/2
        c. 8/27
        d. 1/6
        ''')
    
    while True:
        answer = input("Enter answer (a-d): ").lower()
        if answer in ['a', 'b', 'c', 'd']:
            break
        print("Invalid input! Please enter a, b, c, or d\n")
    
    if answer == 'b':
        print("Correct!")
        score += 20
    else:
        print("Incorrect! The correct answer is b. 3/2")
        
else:
    print(f"\n {icon} Try Again. Please type 'start' to begin next time.")

print(f"\n{'='*45}")
print(f"{' FINAL RESULTS ':=^45}")
print(f"{'='*45}")

print(f"\nName: {name}")
print(f"Score: {score} of 100")
print(f"Course: {Course}")


