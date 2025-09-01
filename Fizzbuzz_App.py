# C:\Users\Hp Envy Pro-4\Documents\0 SQI OCTOBER COHORT\CLASS RESOURCES\8. Python\Assignment

'''
Mr Damilare
python Fizzbuzz_App.py
'''



def fizzbuzz_game():
    print("=" * 45)
    print(f"{' FizzBuzz Challenge ':=^45}")
    print("=" * 45)
    print("Rules:\n- Divisible by 3 ➡ Fizz\n- Divisible by 5 ➡ Buzz\n- Divisible by 3 & 5 ➡ FizzBuzz\n" + "-" * 45)
    
    while True:
        try:
            num = int(input("\nEnter a number (0 to exit): "))
            if num == 0:
                print("\nThanks for playing! Goodbye!")
                break

            else:
                if num % 3 == 0 and num % 5 == 0:
                    print('FizzBuzz')
                elif num % 3 == 0:
                    print('Fizz')
                elif num % 5 == 0:
                    print('Buzz')
                
                else: 
                    print('Unfizz, Unbuzz, Unfizzbuzzable')
            
        except ValueError:
            print("Invalid input! Please enter a valid number.")

# Start the game
fizzbuzz_game()





