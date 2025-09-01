'''
Mr Damilare
python Calculator.py
'''



def calculator():
    # User input
    while True:

        # Arithmetic operations
        print("\n--- Arithmetic Operations ---")
        print("Operators: +, -, *, /, //, %, **")
            
        operator=input("Enter Operator: ")
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if operator == '+':
            print(f"\nAddition: {num1} + {num2} = {num1 + num2}")
        elif operator == '-':
            print(f"Subtraction: {num1} - {num2} = {num1 - num2}")
        elif operator == '*':
            print(f"Multiplication: {num1} * {num2} = {num1 * num2}")
        elif operator == '/':    
            print(f"Division: {num1} / {num2} = {num1 / num2}")
        elif operator == '//':
            print(f"Floor Division: {num1} // {num2} = {num1 // num2}")
        elif operator == '%':
            print(f"Modulus: {num1} % {num2} = {num1 % num2}")
        elif operator == '**':
            print(f"Exponentiation: {num1} ** {num2} = {num1 ** num2}") 
        else:
            print("Invalid choice. Please choice an operator.")

if __name__ == "__main__":
    calculator()