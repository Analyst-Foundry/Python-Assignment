'''
Mr Damilare
all answers : b
python USSD_App.py
'''




import time

# Icons visual
good = '✓'
bad = '✗'

# Print application header
print(f"\n\n{'='*45}")
print(f"{'  CBT App Upgrade  ':=^45}")
print(f"{'='*45}")

# 1. Ask how many students will take the test
while True:
    try:
        num_students = int(input("\nHow many students will take the test? "))
        if num_students > 0:
            break
        print("Number must be at least 1. Try again.")
    except ValueError:
        print("Invalid input. Please enter a number.")

# 2. Collect student names and courses using a for loop and range
students = []  # List to store student dictionaries
for i in range(num_students):
    print(f"\n--- Student #{i+1} ---")
    name = input("Enter student name: ").title()
    course = input("Enter student's course: ").title()
    
    # Create a dictionary for each student
    student_info = {
        "name": name,
        "course": course,
        "score": 0,  # Initialize score to 0
        "subject": "",  # Initialize subject
        "time_taken": "",  # Initialize time taken
        "grade": ""  # Initialize grade
    }
    students.append(student_info)

# 3. Administer test for each student
for student in students:
    print(f"\n\n\n{'='*45}")

    header_text = f" CANDIDATE: {student['name']} "
    print(header_text.ljust(45, '='))
    print(f"{'='*45}")

    print(f'''\nWelcome!!! {student['name']}, {student['course']}. Initial Score: {student['score']} of 100.
You have 10 minutes to complete this examination. Good luck!!!''')  
    
    # Start test confirmation
    start = input("\nType 'start' to begin: ").strip().lower()
    
    if start == 'start':
        start_time = time.time()
        
        # Subject selection menu
        print(f"\n{'  Select Subject ':=^45} ")
        print(f"{' 1. History ':-^45}")
        print(f"{' 2. Science ':-^45}")
        print(f"{' 3. Geography ':-^45}")
        print(f"{' 4. Technology ':-^45}")
        print(f"{' 5. Mathematics ':-^45}")
        
        # Get subject choice
        choice = input("\nEnter your choice (1-5): ")
        
        # History Questions
        if choice == '1':
            print(f"\n{' 1. History ':=^45}")
            
            # Question 1
            print('''\nQuestion 1: Who was the first President of the United States?
            a. Benjamin Franklin
            b. George Washington
            c. Thomas Jefferson
            d. Abraham Lincoln''')
            
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
            
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20  
            else:
                print(f"Incorrect! {bad} The correct answer is b. George Washington")
            
            print(f"Current score: {student['score']} of 100")  


            print('''\nQuestion 2: The Berlin Wall fell in which year?
              
                a. 1985
                b. 1989
                c. 1991
                d. 1975 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20  
            else:
                print(f"Incorrect! {bad} The correct answer is b. 1989")
    
            print(f"Current score: {student['score']} of 100")  


            print('''\nQuestion 3: Which ancient civilization built the pyramids of Giza?
              
                a. Greeks
                b. Egyptians 
                c. Romans
                d. Aztecs 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20  
            else:
                print(f"Incorrect! {bad} The correct answer is b. Egyptians ")
    
            print(f"Current score: {student['score']} of 100")  


            print('''\nQuestion 4: The Magna Carta was signed in which century?
              
                a. 14th century
                b. 13th century
                c. 16th century
                d. 12th century 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20  
            else:
                print(f"Incorrect! {bad} The correct answer is b. 13th century")
    
            print(f"Current score: {student['score']} of 100")  


            print('''\nQuestion 5: Who discovered penicillin?
              
            a. Marie Curie
            b. Alexander Fleming
            c. Louis Pasteur
            d. Albert Einstein 
            ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20  
            else:
                print(f"Incorrect! {bad} The correct answer is b. Alexander Fleming")
    
            print(f"Current score: {student['score']} of 100")  

        elif choice== '2':
            print(f"\n{' 1. Science ':=^45}")

            print('''\nQuestion 1: What is the main gas found in Earth's atmosphere?
              
                a. Oxygen
                b. Nitrogen 
                c. Carbon Dioxide
                d. Hydrogen 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Nitrogen ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 2: Which subatomic particle has a negative charge?
              
                a. Proton
                b. Electron 
                c. Neutron
                d. Nucleus 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Electron ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 3: Photosynthesis primarily occurs in which part of a plant?
              
                a. Roots
                b. Leaves  
                c. Flowers
                d. Stem 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Leaves  ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 4: What is the pH value of pure water?
                a. 5
                b. 7
                c. 8
                d. 0 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. 7")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 5: Which element is essential for human bone health?
              
                a. Iron
                b. Calcium 
                c. Sodium
                d. Potassium
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Calcium ")
    
            # print(f"Current score: {score} of 100")
                pass


        elif choice== '3':
            print(f"\n{' 1. Geography ':=^45}")

            print('''\nQuestion 1: Which continent has the most countries?
              
                a. Asia
                b. Africa 
                c. Europe
                d. South America
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Africa ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 2: The capital of Australia is:
              
                a. Sydney
                b. Canberra 
                c. Melbourne
                d. Perth 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Canberra ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 3: Which desert is the largest in the world?
              
                a. Gobi
                b. Antarctica  
                c. Sahara
                d. Arabian 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Antarctica  ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 4: The Amazon Rainforest is primarily located in:
              
                a. Asia
                b. South America
                c. Africa
                d. Central America 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. South America")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 5: Which ocean is the deepest?
              
                a. Atlantic
                b. Pacific 
                c. Indian
                d. Arctic
                ''')

            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Pacific ")
    
            # print(f"Current score: {score} of 100")
                pass   


        elif choice== '4':
            print(f"\n{' 1. Technology ':=^45}")

            print('''\nQuestion 1: What does "CPU" stand for?

                a. Computer Processing Unit
                b. Central Processing Unit 
                c. Central Program Utility
                d. Core Processing Unit 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Central Processing Unit ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 2: Which protocol secures website connections?
              
                a. HTTP
                b. HTTPS 
                c. FTP
                d. SMTP 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. HTTPS ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 3: What is the primary function of RAM?
              
                a. Long-term storage
                b. Temporary data access 
                c. Graphics rendering
                d. Power supply 
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Temporary data access ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 4: Which company created the Windows OS?
              
                a. Apple
                b. Microsoft 
                c. Google
                d. IBM
                ''')
        
            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Microsoft ")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 5: A "firewall" in computing is used to:
              
                a. Increase internet speed
                b. Block unauthorized access
                c. Store backups
                d. Manage hardware
                ''')

            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. Block unauthorized access")
    
            # print(f"Current score: {score} of 100") 
                pass   


        elif choice== '5':
            print(f"\n{' 1. Mathematics ':=^45}")

            print('''\nQuestion 1: What is 15% of 200?
            a. 15
            b. 30
            c. 45
            d. 60
            ''')

            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. 30")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 2: Solve 3²

                a. 12
                b. 9
                c. 81
                d. 64
                ''')

            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. 9")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 3: If x+7=15, what is x?

                a. 6
                b. 8
                c. 22
                d. 9
                ''')

            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. 8")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 4: What is the area of a rectangle with length 8m and width 5m?

                a. 13 m²
                b. 40 m²
                c. 26 m²
                d. 35 m²
                ''')

            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")
    
            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. 40 m²")
    
            print(f"Current score: {student['score']} of 100")


            print('''\nQuestion 5: Simplify (2/3 × 9/4)

                a. 2/3
                b. 3/2
                c. 8/27
                d. 1/6
                ''')

            while True:
                answer = input("Enter answer (a-d): ").strip().lower()
                if answer in ['a', 'b', 'c', 'd']:
                    break
                print("Invalid input! Please enter a, b, c, or d\n")

            if answer == 'b':
                print(f"Correct! {good}")
                student['score'] += 20
            else:
                print(f"Incorrect! {bad} The correct answer is b. 3/2")
                pass  

    
        else:
            print("Invalid choice. Please enter a number between 1-5.")
            
        # Calculate time taken
        time_taken = time.time() - start_time
        minutes = int(time_taken // 60)
        seconds = int(time_taken % 60)
        
        # Store time taken in student record
        student['time_taken'] = f"{minutes} minutes {seconds} seconds"
        
        # Display final results
        print(f"\n\n{'='*45}")
        print(f"{' FINAL RESULTS ':=^45}")
        print(f"{'='*45}")
        
        print(f"\nStudent: {student['name']}")
        print(f"Score: {student['score']} of 100")  # Now shows actual accumulated score
        print(f"Course: {student['course']}")
        
        # Determine subject based on choice
        subject_map = {  
            '1': 'History',
            '2': 'Science',
            '3': 'Geography',
            '4': 'Technology',
            '5': 'Mathematics'
        }
        subject_name = subject_map.get(choice, 'Unknown')
        student['subject'] = subject_name  # Store subject in student record
        print(f"Subject: {subject_name}")
        
        # Grading scale and store grade
        if student['score'] >= 80:
            grade = "A ★★★★★ Excellent"
        elif student['score'] >= 65:
            grade = "B ★★★★☆ Very Good"
        elif student['score'] >= 55:
            grade = "C ★★★☆☆ Good"
        elif student['score'] >= 45:
            grade = "D ★★☆☆☆ Poor"
        elif student['score'] >= 30:
            grade = "E ★☆☆☆☆ Bad"
        else:
            grade = "F ✘ Fail"
        
        student['grade'] = grade  # Store grade in student record
        print(f"Grade: {grade}")
        
        print(f"Time taken: {minutes} minutes {seconds} seconds")
        print(f"{' End of Examination ':-^45}")
        
    else:
        print(f"\n {bad} Examination not started for {student['name']}.")
        # Set default values for students who didn't start
        student['subject'] = "Not started"
        student['time_taken'] = "N/A"
        student['grade'] = "N/A"
        
    print(f"\n{'='*45}")
    print(f"{' GOOD JOB ':=^45}")
    print(f"{'='*45}\n")

print("\nAll students have completed the examination!")


# Print final result sheet for all students
print(f"\n\n\n{'='*80}")
print(f"{' FINAL RESULT SHEET ':=^80}")
print(f"{'='*80}")

# Print table header
print(f"\n{'S/N':<5} {'Student Name':<20} {'Course':<15} {'Subject':<15} {'Score':<10} {'Grade':<15} {'Time Taken':<15}")
print('-' * 100)

# Print each student's results
for i, student in enumerate(students, 1):
    print(f"{i:<5} {student['name']:<20} {student['course']:<15} {student['subject']:<15} "
          f"{student['score']}/100{'':<2} {student['grade'].split()[0] if student['grade'] != 'N/A' else 'N/A':<15} "
          f"{student['time_taken']:<15}")

# Calculate summary statistics
total_students = len(students)
passed = sum(1 for s in students if isinstance(s['score'], int) and s['score'] >= 45)
failed = total_students - passed
average_score = sum(s['score'] for s in students if isinstance(s['score'], int)) / total_students if total_students > 0 else 0

# Print summary statistics
print("\n\nSUMMARY STATISTICS:")
print(f"Total Students: {total_students}")
print(f"Passed: {passed} (Score >= 45)")
print(f"Failed: {failed}")
print(f"Average Score: {average_score:.1f}/100")

# Print top performers
if total_students > 0:
    top_score = max(s['score'] for s in students if isinstance(s['score'], int))
    top_performers = [s for s in students if s['score'] == top_score]
    
    print("\nTOP PERFORMERS:")
    for student in top_performers:
        print(f"- {student['name']} ({student['course']}): {student['score']}/100")

print(f"\n{'='*45}")
print(f"{' END OF REPORT ':=^45}")
print(f"{'='*45}")

print("\nAll students have completed the examination!")
















# ALTERNATIVE/IMPROVED CODE (based on dictionary used for ICONS)

# import time

# # Icons visuals
# ICONS = {
#     'correct': '✓',
#     'incorrect': '✗',
#     'Excellent': '★★★★★',
#     'Very_good': '★★★★☆',
#     'Good': '★★★☆☆',
#     'Poor': '★★☆☆☆',
#     'Bad': '★☆☆☆☆',
#     'Fail': 'Fail'
# }

# # Questions database
# QUESTIONS = {
#     "History": [
#         {
#             "question": "Who was the first President of the United States?",
#             "options": [
#                 "a. Benjamin Franklin",
#                 "b. George Washington",
#                 "c. Thomas Jefferson",
#                 "d. Abraham Lincoln"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "The Berlin Wall fell in which year?",
#             "options": [
#                 "a. 1985",
#                 "b. 1989",
#                 "c. 1991",
#                 "d. 1975"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which ancient civilization built the pyramids of Giza?",
#             "options": [
#                 "a. Greeks",
#                 "b. Egyptians",
#                 "c. Romans",
#                 "d. Aztecs"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "The Magna Carta was signed in which century?",
#             "options": [
#                 "a. 14th century",
#                 "b. 13th century",
#                 "c. 16th century",
#                 "d. 12th century"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Who discovered penicillin?",
#             "options": [
#                 "a. Marie Curie",
#                 "b. Alexander Fleming",
#                 "c. Louis Pasteur",
#                 "d. Albert Einstein"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Science": [
#         {
#             "question": "What is the main gas found in Earth's atmosphere?",
#             "options": [
#                 "a. Oxygen",
#                 "b. Nitrogen",
#                 "c. Carbon Dioxide",
#                 "d. Hydrogen"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which subatomic particle has a negative charge?",
#             "options": [
#                 "a. Proton",
#                 "b. Electron",
#                 "c. Neutron",
#                 "d. Nucleus"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Photosynthesis primarily occurs in which part of a plant?",
#             "options": [
#                 "a. Roots",
#                 "b. Leaves",
#                 "c. Flowers",
#                 "d. Stem"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "What is the pH value of pure water?",
#             "options": [
#                 "a. 5",
#                 "b. 7",
#                 "c. 8",
#                 "d. 0"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which element is essential for human bone health?",
#             "options": [
#                 "a. Iron",
#                 "b. Calcium",
#                 "c. Sodium",
#                 "d. Potassium"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Geography": [
#         {
#             "question": "Which continent has the most countries?",
#             "options": [
#                 "a. Asia",
#                 "b. Africa",
#                 "c. Europe",
#                 "d. South America"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "The capital of Australia is:",
#             "options": [
#                 "a. Sydney",
#                 "b. Canberra",
#                 "c. Melbourne",
#                 "d. Perth"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which desert is the largest in the world?",
#             "options": [
#                 "a. Gobi",
#                 "b. Antarctica",
#                 "c. Sahara",
#                 "d. Arabian"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "The Amazon Rainforest is primarily located in:",
#             "options": [
#                 "a. Asia",
#                 "b. South America",
#                 "c. Africa",
#                 "d. Central America"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which ocean is the deepest?",
#             "options": [
#                 "a. Atlantic",
#                 "b. Pacific",
#                 "c. Indian",
#                 "d. Arctic"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Technology": [
#         {
#             "question": "What does \"CPU\" stand for?",
#             "options": [
#                 "a. Computer Processing Unit",
#                 "b. Central Processing Unit",
#                 "c. Central Program Utility",
#                 "d. Core Processing Unit"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which protocol secures website connections?",
#             "options": [
#                 "a. HTTP",
#                 "b. HTTPS",
#                 "c. FTP",
#                 "d. SMTP"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "What is the primary function of RAM?",
#             "options": [
#                 "a. Long-term storage",
#                 "b. Temporary data access",
#                 "c. Graphics rendering",
#                 "d. Power supply"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which company created the Windows OS?",
#             "options": [
#                 "a. Apple",
#                 "b. Microsoft",
#                 "c. Google",
#                 "d. IBM"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "A \"firewall\" in computing is used to:",
#             "options": [
#                 "a. Increase internet speed",
#                 "b. Block unauthorized access",
#                 "c. Store backups",
#                 "d. Manage hardware"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Mathematics": [
#         {
#             "question": "What is 15% of 200?",
#             "options": [
#                 "a. 15",
#                 "b. 30",
#                 "c. 45",
#                 "d. 60"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Solve 3²",
#             "options": [
#                 "a. 12",
#                 "b. 9",
#                 "c. 81",
#                 "d. 64"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "If x+7=15, what is x?",
#             "options": [
#                 "a. 6",
#                 "b. 8",
#                 "c. 22",
#                 "d. 9"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "What is the area of a rectangle with length 8m and width 5m?",
#             "options": [
#                 "a. 13 m²",
#                 "b. 40 m²",
#                 "c. 26 m²",
#                 "d. 35 m²"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Simplify (2/3 × 9/4)",
#             "options": [
#                 "a. 2/3",
#                 "b. 3/2",
#                 "c. 8/27",
#                 "d. 1/6"
#             ],
#             "answer": "b"
#         }
#     ]
# }

# def take_test(student_name, course, subject):
#     """Administer test to a student and return score"""
#     score = 0
#     subject_questions = QUESTIONS.get(subject, [])
    
#     print(f"\n{'='*45}")
#     print(f"{f'  {subject} Test for {student_name}  ':=^45}")
#     print(f"{'='*45}")
    
#     print(f"\nWelcome {student_name} ({course})!")
#     print(f"Initial Score: {score} of 100")
#     print("\nYou have 10 minutes to complete this examination. Good luck!!!")
    
#     exam_time = 10 * 60
#     start = input("\nType 'start' to begin: ").strip().lower()
    
#     if start != 'start':
#         print(f"\n{ICONS['incorrect']} Try Again. Please type 'start' to begin next time.")
#         return 0
    
#     start_time = time.time()
    
#     for i, q in enumerate(subject_questions, 1):
#         print(f"\nQuestion {i}: {q['question']}")
#         for option in q['options']:
#             print(f"    {option}")
        
#         while True:
#             answer = input("\nEnter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print(f"{ICONS['incorrect']} Invalid input! Please enter a, b, c, or d")
        
#         if answer == q['answer']:
#             print(f"{ICONS['correct']} Correct!")
#             score += 20
#         else:
#             print(f"{ICONS['incorrect']} Incorrect! The correct answer is {q['answer']}")
        
#         print(f"Current score: {score} of 100")
        
#         # Check time
#         elapsed_time = time.time() - start_time
#         if elapsed_time > exam_time:
#             print("\nTime's up!")
#             break
    
#     return score

# def get_grade(score):
#     """Return grade and performance based on score"""
#     if score >= 80:
#         return "A", "Excellent", ICONS['Excellent']
#     elif score >= 65:
#         return "B", "Very_good", ICONS['Very_good']
#     elif score >= 55:
#         return "C", "Good", ICONS['Good']
#     elif score >= 45:
#         return "D", "Poor", ICONS['Poor']
#     elif score >= 30:
#         return "E", "Bad", ICONS['Bad']
#     else:
#         return "F", "Fail", ICONS['Fail']

# def main():
#     """Main program execution"""
#     print(f"\n\n\n{'='*45}")
#     print(f"{'  CBT App Upgrade  ':=^45}")
#     print(f"{'='*45}")
    
#     # Get number of students
#     while True:
#         try:
#             num_students = int(input("\nHow many students are about to take this test: "))
#             if num_students > 0:
#                 break
#             print("Must be at least 1 student!")
#         except ValueError:
#             print("Invalid input! Please enter a number.")
    
#     # Collect student information
#     students = []
#     for i in range(num_students):
#         print(f"\n{' Student Registration ':-^45}")
#         name = input(f"Enter name for student #{i+1}: ").title()
#         course = input("Enter course: ").title()
#         students.append({"name": name, "course": course})
    
#     # Administer tests
#     results = []
#     for student in students:
#         print(f"\n{' Subject Selection ':-^45}")
#         print("1. History")
#         print("2. Science")
#         print("3. Geography")
#         print("4. Technology")
#         print("5. Mathematics")
        
#         while True:
#             choice = input("\nEnter subject choice (1-5): ")
#             if choice in ['1', '2', '3', '4', '5']:
#                 subject = list(QUESTIONS.keys())[int(choice)-1]
#                 break
#             print("Invalid choice! Please enter 1-5")
        
#         score = take_test(student["name"], student["course"], subject)
#         grade, performance, icon = get_grade(score)
        
#         results.append({
#             "name": student["name"],
#             "course": student["course"],
#             "subject": subject,
#             "score": score,
#             "grade": grade,
#             "performance": performance,
#             "icon": icon
#         })
    
#     # Print final results
#     print(f"\n\n{'='*80}")
#     print(f"{' FINAL RESULTS SHEET ':=^80}")
#     print(f"{'='*80}\n")

#     print(f"{'Name':<20} {'Course':<15} {'Subject':<15} {'Score':<7} {'Grade':<6} {'Performance':<12} {'Icon'}")
#     print(f"{'-'*100}")
    
#     for result in results:
#         print(f"{result['name']:<20} {result['course']:<15} {result['subject']:<15} "
#               f"{result['score']}/100  {result['grade']:<6} {result['performance']:<12} {result['icon']}")
    
#     print(f"\n{'='*80}")
#     print(f"{' GOOD JOB ':=^80}")
#     print(f"{'='*80}")


# if __name__ == "__main__":
#     main()



















# IMPROVED CODE 2.0

# import time

# # Define icons
# good = '✓'
# bad = '✗'

# # Questions in a Dictionary
# subjects = {
#     "History": [
#         {
#             "question": "Who was the first President of the United States?",
#             "options": [
#                 "a. Benjamin Franklin",
#                 "b. George Washington",
#                 "c. Thomas Jefferson",
#                 "d. Abraham Lincoln"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "The Berlin Wall fell in which year?",
#             "options": [
#                 "a. 1985",
#                 "b. 1989",
#                 "c. 1991",
#                 "d. 1975"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which ancient civilization built the pyramids of Giza?",
#             "options": [
#                 "a. Greeks",
#                 "b. Egyptians",
#                 "c. Romans",
#                 "d. Aztecs"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "The Magna Carta was signed in which century?",
#             "options": [
#                 "a. 14th century",
#                 "b. 13th century",
#                 "c. 16th century",
#                 "d. 12th century"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Who discovered penicillin?",
#             "options": [
#                 "a. Marie Curie",
#                 "b. Alexander Fleming",
#                 "c. Louis Pasteur",
#                 "d. Albert Einstein"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Science": [
#         {
#             "question": "What is the main gas found in Earth's atmosphere?",
#             "options": [
#                 "a. Oxygen",
#                 "b. Nitrogen",
#                 "c. Carbon Dioxide",
#                 "d. Hydrogen"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which subatomic particle has a negative charge?",
#             "options": [
#                 "a. Proton",
#                 "b. Electron",
#                 "c. Neutron",
#                 "d. Nucleus"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Photosynthesis primarily occurs in which part of a plant?",
#             "options": [
#                 "a. Roots",
#                 "b. Leaves",
#                 "c. Flowers",
#                 "d. Stem"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "What is the pH value of pure water?",
#             "options": [
#                 "a. 5",
#                 "b. 7",
#                 "c. 8",
#                 "d. 0"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which element is essential for human bone health?",
#             "options": [
#                 "a. Iron",
#                 "b. Calcium",
#                 "c. Sodium",
#                 "d. Potassium"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Geography": [
#         {
#             "question": "Which continent has the most countries?",
#             "options": [
#                 "a. Asia",
#                 "b. Africa",
#                 "c. Europe",
#                 "d. South America"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "The capital of Australia is:",
#             "options": [
#                 "a. Sydney",
#                 "b. Canberra",
#                 "c. Melbourne",
#                 "d. Perth"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which desert is the largest in the world?",
#             "options": [
#                 "a. Gobi",
#                 "b. Antarctica",
#                 "c. Sahara",
#                 "d. Arabian"
#             ],
#             "answer": "b"  
#         },
#         {
#             "question": "The Amazon Rainforest is primarily located in:",
#             "options": [
#                 "a. Asia",
#                 "b. South America",
#                 "c. Africa",
#                 "d. Central America"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which ocean is the deepest?",
#             "options": [
#                 "a. Atlantic",
#                 "b. Pacific",
#                 "c. Indian",
#                 "d. Arctic"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Technology": [
#         {
#             "question": "What does \"CPU\" stand for?",
#             "options": [
#                 "a. Computer Processing Unit",
#                 "b. Central Processing Unit",
#                 "c. Central Program Utility",
#                 "d. Core Processing Unit"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which protocol secures website connections?",
#             "options": [
#                 "a. HTTP",
#                 "b. HTTPS",
#                 "c. FTP",
#                 "d. SMTP"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "What is the primary function of RAM?",
#             "options": [
#                 "a. Long-term storage",
#                 "b. Temporary data access",
#                 "c. Graphics rendering",
#                 "d. Power supply"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Which company created the Windows OS?",
#             "options": [
#                 "a. Apple",
#                 "b. Microsoft",
#                 "c. Google",
#                 "d. IBM"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "A \"firewall\" in computing is used to:",
#             "options": [
#                 "a. Increase internet speed",
#                 "b. Block unauthorized access",
#                 "c. Store backups",
#                 "d. Manage hardware"
#             ],
#             "answer": "b"
#         }
#     ],

#     "Mathematics": [
#         {
#             "question": "What is 15% of 200?",
#             "options": [
#                 "a. 15",
#                 "b. 30",
#                 "c. 45",
#                 "d. 60"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Solve 3²",
#             "options": [
#                 "a. 12",
#                 "b. 9",
#                 "c. 81",
#                 "d. 64"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "If x+7=15, what is x?",
#             "options": [
#                 "a. 6",
#                 "b. 8",
#                 "c. 22",
#                 "d. 9"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "What is the area of a rectangle with length 8m and width 5m?",
#             "options": [
#                 "a. 13 m²",
#                 "b. 40 m²",
#                 "c. 26 m²",
#                 "d. 35 m²"
#             ],
#             "answer": "b"
#         },
#         {
#             "question": "Simplify (2/3 × 9/4)",
#             "options": [
#                 "a. 2/3",
#                 "b. 3/2",
#                 "c. 8/27",
#                 "d. 1/6"
#             ],
#             "answer": "b"
#         }
#     ]
# }

# import time
# from tabulate import tabulate

# # Define icons
# good = '✓'
# bad = '✗'


# # Print application header
# def print_header(title):
#     print(f"\n\n{'='*80}")
#     print(f"{f'  {title}  ':=^80}")
#     print(f"{'='*80}")

# # Function to administer a test
# def administer_test(student):
#     print_header(f"CANDIDATE: {student['name']}")
    
#     print(f'''\nWelcome!!! {student['name']}, {student['course']}.
# You have 10 minutes to complete this examination. Good luck!!!''')
    
#     # Start test confirmation
#     if input("\nType 'start' to begin: ").strip().lower() != 'start':
#         print(f"\n {bad} Examination not started for {student['name']}.")
#         return

#     start_time = time.time()
#     time_limit = 10 * 60  # 10 minutes in seconds
    
#     # Subject selection menu
#     print_header("Select Subject")
#     for i, subject in enumerate(subjects.keys(), 1):
#         print(f"{f' {i}. {subject} ':-^45}")
    
#     # Get subject choice
#     while True:
#         choice = input("\nEnter your choice (1-5): ")
#         if choice in ['1', '2', '3', '4', '5']:
#             break
#         print("Invalid choice. Please enter a number between 1-5.")
    
#     subject_name = list(subjects.keys())[int(choice)-1]
#     student['subject'] = subject_name  # Store subject in student record
#     questions = subjects[subject_name]
#     print_header(f"{subject_name} Test")
    
#     # Ask each question
#     for q_num, question in enumerate(questions, 1):
#         # Check if time has expired
#         elapsed_time = time.time() - start_time
#         if elapsed_time >= time_limit:
#             print("\n\nTime's up!")
#             break
            
#         print(f"\nQuestion {q_num}: {question['question']}")
#         for option in question['options']:
#             print(f"    {option}")
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
        
#         if answer == question['answer']:
#             print(f"Correct! {good}")
#             student['score'] += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is {question['answer']}.")
        
#         print(f"Current score: {student['score']} of 100")
    
#     # Calculate time taken
#     time_taken = time.time() - start_time
#     minutes = int(time_taken // 60)
#     seconds = int(time_taken % 60)
#     student['time_taken'] = f"{minutes} min {seconds} sec"
    
#     # Determine grade
#     if student['score'] >= 80:
#         grade = "A ★★★★★ Excellent"
#     elif student['score'] >= 65:
#         grade = "B ★★★★☆ Very Good"
#     elif student['score'] >= 55:
#         grade = "C ★★★☆☆ Good"
#     elif student['score'] >= 45:
#         grade = "D ★★☆☆☆ Poor"
#     elif student['score'] >= 30:
#         grade = "E ★☆☆☆☆ Bad"
#     else:
#         grade = "F ✘ Fail"
#     student['grade'] = grade
    
#     # Display final results
#     print_header("FINAL RESULTS")
#     print(f"\nStudent: {student['name']}")
#     print(f"Score: {student['score']} of 100")
#     print(f"Course: {student['course']}")
#     print(f"Subject: {subject_name}")
#     print(f"Grade: {grade}")
#     print(f"Time taken: {student['time_taken']}")
#     print(f"{' End of Examination ':-^45}")
#     print(f"\n{'='*45}")
#     print(f"{' GOOD JOB ':=^45}")
#     print(f"{'='*45}\n")

# # Function to print comprehensive result sheet
# def print_result_sheet(students):
#     print_header("EXAMINATION RESULT SHEET")
    
#     # Prepare data for tabulation
#     table_data = []
#     for i, student in enumerate(students, 1):
#         table_data.append([
#             i,
#             student['name'],
#             student['course'],
#             student['subject'],
#             f"{student['score']}/100",
#             student['grade'].split()[0],  # Just the letter grade
#             student['time_taken']
#         ])
    
#     # Print results table
#     headers = ["S/N", "Student Name", "Course", "Subject", "Score", "Grade", "Time Taken"]
#     print(tabulate(table_data, headers=headers, tablefmt="grid", numalign="center", stralign="center"))
    
#     # Calculate statistics
#     total_students = len(students)
#     average_score = sum(s['score'] for s in students) / total_students
#     pass_count = sum(1 for s in students if s['score'] >= 45)
#     pass_rate = (pass_count / total_students) * 100
    
#     print("\n\nEXAMINATION SUMMARY:")
#     print(f"- Total Students: {total_students}")
#     print(f"- Average Score: {average_score:.1f}/100")
#     print(f"- Pass Rate: {pass_rate:.1f}% ({pass_count} passed, {total_students - pass_count} failed)")
    
#     # Find top performers
#     if students:
#         top_score = max(s['score'] for s in students)
#         top_performers = [s for s in students if s['score'] == top_score]
        
#         print("\nTOP PERFORMERS:")
#         for student in top_performers:
#             print(f"- {student['name']} ({student['course']}): {student['score']}/100")
    
#     print("\n" + "="*45)
#     print(f"{' END OF REPORT ':=^45}")
#     print("="*45)

# # Main application 
# print_header("CBT App Upgrade")

# # 1. Get number of students
# num_students = 0
# while num_students <= 0:
#     try:
#         num_students = int(input("\nHow many students will take the test? "))
#         if num_students <= 0:
#             print("Number must be at least 1. Try again.")
#     except ValueError:
#         print("Invalid input. Please enter a positive integer.")

# # 2. Collect student information
# students = []
# for i in range(num_students):
#     print(f"\n--- Student #{i+1} ---")
#     name = input("Enter student name: ").title()
#     course = input("Enter student's course: ").title()
#     students.append({"name": name, "course": course, "score": 0})

# # 3. Administer tests
# for student in students:
#     administer_test(student)

# # 4. Print comprehensive result sheet
# print("\n\nGenerating examination report...")
# time.sleep(2)  # Simulate processing time
# print_result_sheet(students)
# print("\nAll students have completed the examination!")













# ORIGINAL CODE: That started my decent into madness

# import time

# # Icons visual
# good = '✓'
# bad = '✗'

# name = input("\nEnter your name: ").title()
# course = input("Enter your course: ").title()  # Correction: Fixed variable name casing
# score = 0  # Correction: Changed from string to integer

# print(f'''\nWelcome!!! {name}, {course}. Initial Score: {score} of 100.
# You have 10 minutes to complete this examination. Good luck!!!''')

# exam_time = 10 * 60
# start = input("\nType start to begin: ").strip().lower()

# if start == 'start':
#     start_time = time.time()

#     print(f"\n{'  Select Course ':=^45} ")
#     print(f"{' 1. History ':-^45}")
#     print(f"{' 2. Science ':-^45}")
#     print(f"{' 3. Geography ':-^45}")
#     print(f"{' 4. Technology ':-^45}")
#     print(f"{' 5. Mathematics ':-^45}")

#     choice = input("\nEnter your choice (1-5): ")
#     subject = ""  # Correction: Initialize subject variable

#     if choice == '1':
#         subject = "History"  # Correction: Store subject
#         print(f"\n{' 1. History ':=^45}")

#         print('''\nQuestion 1: Who was the first President of the United States?
              
#             a. Benjamin Franklin
#             b. George Washington
#             c. Thomas Jefferson
#             d. Abraham Lincoln 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. George Washington")
    
#         print(f"Current score: {score} of 100")

#         print('''\nQuestion 2: The Berlin Wall fell in which year?
              
#             a. 1985
#             b. 1989
#             c. 1991
#             d. 1975 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 1989")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 3: Which ancient civilization built the pyramids of Giza?
              
#             a. Greeks
#             b. Egyptians 
#             c. Romans
#             d. Aztecs 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Egyptians ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 4: The Magna Carta was signed in which century?
              
#             a. 14th century
#             b. 13th century
#             c. 16th century
#             d. 12th century 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 13th century")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 5: Who discovered penicillin?
              
#             a. Marie Curie
#             b. Alexander Fleming
#             c. Louis Pasteur
#             d. Albert Einstein 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Alexander Fleming")
    
#         # print(f"Current score: {score} of 100")


#     elif choice== '2':
#         print(f"\n{' 1. Science ':=^45}")

#         print('''\nQuestion 1: What is the main gas found in Earth's atmosphere?
              
#             a. Oxygen
#             b. Nitrogen 
#             c. Carbon Dioxide
#             d. Hydrogen 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Nitrogen ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 2: Which subatomic particle has a negative charge?
              
#             a. Proton
#             b. Electron 
#             c. Neutron
#             d. Nucleus 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Electron ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 3: Photosynthesis primarily occurs in which part of a plant?
              
#             a. Roots
#             b. Leaves  
#             c. Flowers
#             d. Stem 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Leaves  ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 4: What is the pH value of pure water?
#             a. 5
#             b. 7
#             c. 8
#             d. 0 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 7")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 5: Which element is essential for human bone health?
              
#             a. Iron
#             b. Calcium 
#             c. Sodium
#             d. Potassium
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Calcium ")
    
#         # print(f"Current score: {score} of 100")


#     elif choice== '3':
#         print(f"\n{' 1. Geography ':=^45}")

#         print('''\nQuestion 1: Which continent has the most countries?
              
#             a. Asia
#             b. Africa 
#             c. Europe
#             d. South America
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Africa ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 2: The capital of Australia is:
              
#             a. Sydney
#             b. Canberra 
#             c. Melbourne
#             d. Perth 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Canberra ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 3: Which desert is the largest in the world?
              
#             a. Gobi
#             b. Antarctica  
#             c. Sahara
#             d. Arabian 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Antarctica  ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 4: The Amazon Rainforest is primarily located in:
              
#             a. Asia
#             b. South America
#             c. Africa
#             d. Central America 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. South America")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 5: Which ocean is the deepest?
              
#             a. Atlantic
#             b. Pacific 
#             c. Indian
#             d. Arctic
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Pacific ")
    
#         # print(f"Current score: {score} of 100")   


#     elif choice== '4':
#         print(f"\n{' 1. Technology ':=^45}")

#         print('''\nQuestion 1: What does "CPU" stand for?
              
#             a. Computer Processing Unit
#             b. Central Processing Unit 
#             c. Central Program Utility
#             d. Core Processing Unit 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Central Processing Unit ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 2: Which protocol secures website connections?
              
#             a. HTTP
#             b. HTTPS 
#             c. FTP
#             d. SMTP 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. HTTPS ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 3: What is the primary function of RAM?
              
#             a. Long-term storage
#             b. Temporary data access 
#             c. Graphics rendering
#             d. Power supply 
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Temporary data access ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 4: Which company created the Windows OS?
              
#             a. Apple
#             b. Microsoft 
#             c. Google
#             d. IBM
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Microsoft ")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 5: A "firewall" in computing is used to:
              
#             a. Increase internet speed
#             b. Block unauthorized access
#             c. Store backups
#             d. Manage hardware
#             ''')
        
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. Block unauthorized access")
    
#         # print(f"Current score: {score} of 100")    


#     elif choice== '5':
#         print(f"\n{' 1. Mathematics ':=^45}")

#         print('''\nQuestion 1: What is 15% of 200?
#         a. 15
#         b. 30
#         c. 45
#         d. 60
#         ''')

#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 30")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 2: Solve 3²

#             a. 12
#             b. 9
#             c. 81
#             d. 64
#             ''')
    
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 9")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 3: If x+7=15, what is x?

#             a. 6
#             b. 8
#             c. 22
#             d. 9
#             ''')
    
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 8")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 4: What is the area of a rectangle with length 8m and width 5m?

#             a. 13 m²
#             b. 40 m²
#             c. 26 m²
#             d. 35 m²
#             ''')
    
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")
    
#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 40 m²")
    
#         print(f"Current score: {score} of 100")


#         print('''\nQuestion 5: Simplify (2/3 × 9/4)

#             a. 2/3
#             b. 3/2
#             c. 8/27
#             d. 1/6
#             ''')
    
#         while True:
#             answer = input("Enter answer (a-d): ").strip().lower()
#             if answer in ['a', 'b', 'c', 'd']:
#                 break
#             print("Invalid input! Please enter a, b, c, or d\n")

#         if answer == 'b':
#             print(f"Correct! {good}")
#             score += 20
#         else:
#             print(f"Incorrect! {bad} The correct answer is b. 3/2")  

#     else:
#         print("Invalid choice. Please enter a number between 1-5.")

#     # Calculate time taken for the exam
#     time_taken = time.time() - start_time
#     minutes = int(time_taken // 60)
#     seconds = int(time_taken % 60)

# else:
#     print(f"\n {bad} Try Again. Please type 'start' to begin next time.")
#     time_taken = 0
#     minutes = 0
#     seconds = 0
#     subject = "Not attempted"  # Correction: Set default subject


# print(f"\n{'='*45}")
# print(f"{' FINAL RESULTS ':=^45}")
# print(f"{'='*45}")

# print(f"\nName: {name}")
# print(f"Course: {course}")
# print(f"Subject: {subject}")  # Correction: Use stored subject
# print(f"Score: {score} of 100")  # Correction: Show actual score

# # Grading Scale Descriptors
# ICONS = {
#     'Excellent': '★★★★★',
#     'Very_good': '★★★★☆',
#     'Good': '★★★☆☆',
#     'Poor': '★★☆☆☆',
#     'Bad': '★☆☆☆☆',
#     'Fail': '✘ Fail'
# }

# # Correction: Removed unnecessary while loop and simplified grading
# if score >= 80:
#     print(f"Grade: A {ICONS['Excellent']} Excellent")
# elif score >= 65:
#     print(f"Grade: B {ICONS['Very_good']} Very Good")
# elif score >= 55:
#     print(f"Grade: C {ICONS['Good']} Good")
# elif score >= 45:
#     print(f"Grade: D {ICONS['Poor']} Poor")
# elif score >= 30:
#     print(f"Grade: E {ICONS['Bad']} Bad")
# else:
#     print(f"Grade: F {ICONS['Fail']}")

# print(f"Time taken: {minutes} minutes {seconds} seconds")
# print(f"{' End of Examination ':-^45}")

# print(f"\n{'='*45}")
# print(f"{' GOOD JOB ':=^45}")
# print(f"{'='*45}")