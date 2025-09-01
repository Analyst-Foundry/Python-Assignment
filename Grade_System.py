'''
Mr Damilare
python Grade_System.py
Don't know why my icons are not displaying in the prompt, they look funny instead. Any Ideas?
'''


# Grading Scale Descriptors
ICONS = {
    'excellent': '★★★★★',
    'very_good': '★★★★☆',
    'good': '★★★☆☆',
    'poor': '★★☆☆☆',
    'bad': '★☆☆☆☆',
    'fail': 'Fail'
}

while True:
    try:
        grade = int(input("\nEnter Grade (0-100): "))
        
        if grade < 0 or grade > 100:
            print("Invalid: Must be 0-100. Try again.")
            continue
            
        if grade >= 80:
            print(f"Grade: A {ICONS['excellent']}")
        elif grade >= 65:
            print(f"Grade: B {ICONS['very_good']}")
        elif grade >= 55:
            print(f"Grade: C {ICONS['good']}")
        elif grade >= 45:
            print(f"Grade: D {ICONS['poor']}")
        elif grade >= 30:
            print(f"Grade: E {ICONS['bad']}")
        else:
            print(f"Grade: F {ICONS['fail']}")
            
        break 
        
    except ValueError:
        print("Invalid: Must be a number. Try again.")



