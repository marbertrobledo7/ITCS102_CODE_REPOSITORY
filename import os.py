import os
import time
import webbrowser


ACTIVITIES = {
    "Activity 1: Hello World": {
        "lesson": (
            "=== CONCEPT: THE PRINT STATEMENT ===\n"
            "The 'print()' function is the most fundamental command in Python.\n"
            "It tells the computer to display information on the screen.\n\n"
            "HOW IT WORKS:\n"
            "1. We write print() \n"
            "2. Inside the parentheses, we put what we want to display.\n"
            "3. Text (called a String) must be wrapped in quotation marks.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It outputs 'Hello World' and your name to the screen."
        ),
        "code": """
print("Hello World")
print("My name is Marbert Robledo")
"""
    },
    
    "Activity 2: Print Variations": {
        "lesson": (
            "=== CONCEPT: SEQUENTIAL EXECUTION ===\n"
            "Python reads code from top to bottom, line by line.\n\n"
            "HOW IT WORKS:\n"
            "If you write multiple print() statements, Python will execute them in the exact order they appear.\n"
            "Each print() statement automatically moves to a new line when it finishes.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It repeats your name and course to show how the interpreter reads one line, finishes it, and moves on."
        ),
        "code": """
print("Marbert Robledo")
print("Marbert Robledo")
print("Marbert Robledo")
print("Bachelor of Science in Information Technology")
"""
    },

    "Activity 3: Variables & Data Types": {
        "lesson": (
            "=== CONCEPT: VARIABLES AND DATA TYPES ===\n"
            "A variable is a labeled box in the computer's memory where you store data.\n"
            "You create one by assigning a value using the equals sign (=).\n\n"
            "DATA TYPES USED HERE:\n"
            "1. Integer (int): Whole numbers (e.g., 14, 25, 50).\n"
            "2. Float: Numbers with decimals (e.g., 165.4, 58.9).\n"
            "3. String (str): Text wrapped in quotes (e.g., 'Marbert').\n"
            "4. Boolean (bool): True or False.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It creates variables of different types and prints them combined with text."
        ),
        "code": """
Male = 14
female = 25
chair = 50

my_height = 165.4
temperature = 58.9
grade = 99.9

myname = "Marbert Robledo"
mymom = "marilou robledo"
mycat = "adolf hitler"

isinlove = True
ishaveacat = True
ishaveafather = True

print("Hi my name is ", myname)
print("Hi my mom is ", mymom)
print("our cat name is ", mycat)
"""
    },

    "Activity 4: Escape Sequences": {
        "lesson": (
            "=== CONCEPT: ESCAPE CHARACTERS ===\n"
            "If you want to print a quotation mark, but quotes are used to define the string, you use a backslash '\\'.\n\n"
            "HOW IT WORKS:\n"
            "- \\\" : Prints a literal double quote.\n"
            "- \\n : Forces a new line.\n"
            "- \\t : Inserts a tab space.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It prints a quote that includes double quotes inside the string without breaking the code."
        ),
        "code": """
godspeed = "\\"you only lived once.\\" Kung ikaw ay masaya tumawa ka"
print(godspeed)
"""
    },

    "Activity 5: Arithmetic Operators": {
        "lesson": (
            "=== CONCEPT: ARITHMETIC OPERATORS ===\n"
            "Python acts as a calculator:\n"
            "+ (Addition), - (Subtraction), * (Multiplication), / (Division)\n"
            "// (Floor Division), ** (Exponent), % (Modulus/Remainder)\n\n"
            "WHAT THIS CODE DOES:\n"
            "It applies every math operator to the numbers 67 and 76 and prints the results."
        ),
        "code": """
a = 67
b = 76
sum = a + b
print("The sum of", a, "plus", b, "is", sum)
print("The difference of", a, "minus", b, "is", a - b)
print("The product of", a, "times", b, "is", a * b)
print("The quotient of", a, "division", b, "is", a / b)
print("The floor division of", a, "and", b, "is", a // b)
print("The exponent of", a, "to", b, "is", a ** b)
print("The modulus of", a, "and", b, "is", a % b)
"""
    },

    "Activity 6: User Input": {
        "lesson": (
            "=== CONCEPT: USER INPUT ===\n"
            "The 'input()' function pauses the program and waits for the user to type something.\n\n"
            "HOW IT WORKS:\n"
            "- input() returns text (a String).\n"
            "- eval(input()) converts the text into a number for math.\n"
            "- type() tells you the data type of a variable.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It asks for a number, adds 5, and checks its type. Then it asks for your name."
        ),
        "code": """
try:
    x = eval(input("Enter a number (e.g., 12) --> "))
    total = x + 5
    print("The data type of your input is:", type(x))
except Exception as e:
    print("Error:", e)

name = input("What is your name? --> ")
print("Hi,", name, ", how are you doing today?")
"""
    },

    "Activity 7: Assignment Operators": {
        "lesson": (
            "=== CONCEPT: ASSIGNMENT & ACCUMULATION ===\n"
            "The equals sign (=) takes the value on the right and stores it in the variable on the left.\n\n"
            "HOW IT WORKS:\n"
            "We use a variable called 'total' to accumulate results step-by-step based on new user inputs.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It asks for 10 numbers, step-by-step, and continuously updates the 'total' variable."
        ),
        "code": """
x = 2
n1 = eval(input("input a number ---> "))
total = n1 + x 
n2 = eval(input("Input number --->"))
total = n1 + n2 + x
n3 = eval(input("Input number --->"))
total = n1 + n2 + x - n3
n4 = eval(input("Input number --->"))
total = n1 + n2 + x - n3 * n4
n5 = eval(input("Input number --->"))
total = n1 + n2 + x - n3 * n4 * n5
n6 = eval(input("Input number --->"))
total = n1 + n2 + x - n3 * n4 * n5 / n6
n7 = eval(input("Input number --->"))
total = n1 + n2 + x - n3 * n4 * n5 / n6 + n7
n8 = eval(input("Input number --->"))
total = n1 + n2 + x - n3 * n4 * n5 / n6 + n7 - n8
n9 = eval(input("Input number --->"))
total = n1 + n2 + x - n3 * n4 * n5 / n6 + n7 - n8 + n9
n10 = eval(input("Input number --->"))
total = n1 + n2 + x - n3 * n4 * n5 / n6 + n7 - n8 + n9 / n10
print("Final total:", total)
"""
    },

    "Activity 8: String Concatenation": {
        "lesson": (
            "=== CONCEPT: STRING CONCATENATION ===\n"
            "Concatenation means joining strings together using the '+' operator.\n\n"
            "HOW IT WORKS:\n"
            "We start with an empty string: hobbies = \"\"\n"
            "Then we use '+=' to add new input to the existing string.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It asks for two hobbies and combines them into one long sentence."
        ),
        "code": """
hobbies = "" 
h = input("What are your hobbies --> ")
hobbies += h + ", "
h = input("What else --> ")
hobbies += h 
print("So, my hobbies are ", hobbies)
"""
    },

    "Activity 9: Comparison Operators": {
        "lesson": (
            "=== CONCEPT: COMPARISON OPERATORS ===\n"
            "These operators ask a question and return a Boolean (True or False).\n"
            "> (Greater than), < (Less than), >= (Greater or equal), == (Equal), != (Not equal)\n\n"
            "WHAT THIS CODE DOES:\n"
            "It compares numbers 9 and 5, and compares two strings to see if they are identical."
        ),
        "code": """
x = 9
y = 5
print("Is x > y?", x > y)
print("Is x < y?", x < y)
print("Is x >= y?", x >= y)
print("Is x <= y?", x <= y)
print("Is x == y?", x == y)

text1 = "twentyfive"
text2 = "twentynine"
print("Are strings equal?", text1 == text2)
print("Are strings not equal?", text1 != text2)
"""
    },

    "Activity 10: Logical Operators": {
        "lesson": (
            "=== CONCEPT: LOGICAL OPERATORS ===\n"
            "- 'and': True if BOTH statements are true.\n"
            "- 'or': True if AT LEAST ONE statement is true.\n"
            "- 'not': Reverses the result.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It compares three numbers using complex logical combinations to show how Python decides True/False."
        ),
        "code": """
a = 56
b = 34
c = 23
print("Is a > b?", a > b)
print("Is c < a?", c < a)
print("Complex logic 1:", a > b or c < a and c == b)
print("Is a not equal to b?", a != b)
print("Complex logic 2:", not (a > b or c < a and c == b))
print("Complex logic 3:", not (a > b or c < a and c != b))
"""
    },

    "Activity 11: Basic If-Else": {
        "lesson": (
            "=== CONCEPT: CONDITIONAL STATEMENTS (IF/ELSE) ===\n"
            "The 'if' statement checks a condition. If True, it runs the indented code. \n"
            "If False, the 'else' block runs instead.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It acts as a security gate. It checks if the username and password match."
        ),
        "code": """
username = 'marbertlovesclaire'
password = 'lovesyouasalways'

u = input('input username--> ')
p = input('input password--> ')

if username == u and p == password:
    print("ACCESS GRANTED")
else:
    print("YOU ARE DENIED")
"""
    },

    "Activity 12: Secure Password Input": {
        "lesson": (
            "=== CONCEPT: THE GETPASS MODULE ===\n"
            "Regular input() shows the password on screen. 'getpass' hides it for security.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It does the same security check as Activity 11, but your password is invisible when typing."
        ),
        "code": """
import getpass

username = 'marbertlovesclaire'
password = 'lovesyouasalways'

u = input('input username--> ')
p = getpass.getpass('input password--> ')

if username == u and p == password:
    print("ACCESS GRANTED")
else:
    print("YOU ARE DENIED")
"""
    },

    "Activity 13: If-Elif-Else Chains": {
        "lesson": (
            "=== CONCEPT: ELIF (ELSE IF) ===\n"
            "Used when you have more than two possible outcomes. Python checks each condition\n"
            "from top to bottom and stops at the first True one.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It takes an age input and categorizes the person into INFANT, KID, TEENAGER, etc."
        ),
        "code": """
age = int(input("input age --->   "))

if age >= 1 and age <= 5:
    print("INFANT")
elif age >= 6 and age <= 12:
    print("KID")
elif age >= 13 and age <= 19:
    print("TEENAGER")
elif age >= 20 and age <= 29:
    print("EARLY ADULTHOOD")
elif age >= 30 and age <= 45:
    print("ADULT")
elif age >= 46 and age <= 59:
    print("ADVANCED ADULTHOOD")
elif age >= 60 and age <= 167:
    print("SENIOR")
else: 
    print("INVALID")
"""
    },

    "Activity 14: Nested Conditions": {
        "lesson": (
            "=== CONCEPT: NESTED IF STATEMENTS ===\n"
            "An 'if' statement inside another 'if' statement. It checks secondary conditions\n"
            "only if the first condition is met.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It simulates a loan application, checking age, employment, credit score, and income."
        ),
        "code": """
age = int(input("Enter your age: --->   "))
is_employed = input("Are you employed? (yes/no): ---> ").lower() == 'yes'
credit_score = int(input("Enter your current credit score: ---> "))
annual_income = float(input("How much is your annual income? ---> "))
has_collateral = input("Do you have a collateral? (Yes/No): ---> ").lower() == 'yes'

if age >= 21 and is_employed == True:
    print("Applicant pass baseline requirements")
    if credit_score >= 750:
        print("You have a high credit score")
        if annual_income >= 100000:
            print("You have a high salary and a high credit score. Rate: 4.5%")
    elif credit_score >= 600 and credit_score < 750:
        if has_collateral == True:
            print("You have a fair credit score and collateral. Rate: 7.0%")
        elif annual_income <= 40000:
            print("Low salary with fair credit score. Rate: 9.5%")
        else:
            print("Fair credit score with no collateral. Rate: 8.0%")
    else:
        print("Failed credit score check")
else:
    print("Rejected")
"""
    },

    "Activity 15: Intro to For Loops": {
        "lesson": (
            "=== CONCEPT: FOR LOOPS ===\n"
            "A loop repeats code. A 'for' loop runs a specific number of times using range().\n\n"
            "WHAT THIS CODE DOES:\n"
            "It prints 'Washing dirty clothes' 10 times (range(10) goes from 0 to 9)."
        ),
        "code": """
for bilang in range(10):
    print("Washing dirty clothes")
name = input("What is your name? ")
print("Hi my name is", name)
print("Clothes already washed")
"""
    },

    "Activity 16: Loop Variables": {
        "lesson": (
            "=== CONCEPT: LOOP ITERATION VARIABLE ===\n"
            "In 'for x in range(10)', the 'x' changes value every loop (0, 1, 2, etc.).\n\n"
            "WHAT THIS CODE DOES:\n"
            "It uses 'marbert' as a counter and prints the current count alongside a message."
        ),
        "code": """
for marbert in range(10):
    print(marbert, " - Marbert LOVES U")

for marbert in range(0, 10):
    print("marbert")
"""
    },

    "Activity 17: Loop Parameters (Start, Stop, Step)": {
        "lesson": (
            "=== CONCEPT: RANGE PARAMETERS ===\n"
            "range(start, stop, step). \n"
            "range(10, 0, -1) counts down. range(1, 11, 1) counts up.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It counts backwards from 10 to 1, then forwards from 1 to 10 on the same line."
        ),
        "code": """
for x in range(10, 0, -1):
    print(x)

for y in range(1, 11, 1):
    print(y, end="-")
print() 
"""
    },

    "Activity 18: Nested Loops": {
        "lesson": (
            "=== CONCEPT: NESTED LOOPS ===\n"
            "A loop inside another loop. The inner loop runs completely for every single iteration of the outer loop.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It prints numbers 1-10, ten times in a row, separated by arrows."
        ),
        "code": """
for x in range(10, 0, -1):
    for y in range(1, 11, 1):
        print(y, end="------->")
    print("-sana tayo nalang baby ko")
"""
    },

    "Activity 19: Loop Patterns": {
        "lesson": (
            "=== CONCEPT: PATTERN PRINTING ===\n"
            "Using loops and the 'end' parameter to draw shapes. The inner loop prints stars on one line.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It draws a triangle made of stars."
        ),
        "code": """
for x in range(1, 6):
    for y in range(1, x):
        print("*", end=" ")
    print()

for y in range(6, 1, -1):
    print("*", end=" ")
print()
"""
    },

    "Activity 20: While Loops": {
        "lesson": (
            "=== CONCEPT: WHILE LOOPS ===\n"
            "A 'while' loop runs AS LONG AS a condition remains True. Used when you don't know the exact number of repetitions.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It endlessly asks for a username and password until the correct ones are typed."
        ),
        "code": """
u = "Marbertcutie"
p = "Marbertlovesclaire"
isLogin = False
while isLogin == False:
    username = input("Input USERNAME ------> ")
    password = input("input PASSWORD----> ")
    if username == u and password == p:
        print("Access granted")
        isLogin = True
    else:
        print("MALI KA BOY")
        isLogin = False
"""
    },

    "Activity 21: While Loop with Break": {
        "lesson": (
            "=== CONCEPT: THE BREAK STATEMENT ===\n"
            "The 'break' keyword immediately exits the loop, even if the condition is still True.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It adds numbers until you type 0, which triggers the break and prints the total."
        ),
        "code": """
sum = 0
back = True
while back == True:
    x = int(input("Please enter a number (0 to stop): "))
    if x == 0:
        print("loop terminated. Total:", sum)
        break
    else:
        sum += x
        print("Current total is ", sum)
"""
    },

    "Activity 22: List Methods": {
        "lesson": (
            "=== CONCEPT: LISTS & METHODS ===\n"
            "A List holds multiple values. \n"
            "- append(): Adds to the end.\n"
            "- insert(): Adds at a specific index.\n"
            "- pop(): Removes the last item.\n"
            "- remove(): Removes a specific item.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It creates a list of fruits, adds to it, removes from it, and prints portions of it."
        ),
        "code": """
fruit_basket = ["longgan", "lipule", "duhat", "atis", "kaimito"]
print(fruit_basket)
fruit_basket.append("mangga")
fruit_basket.insert(1, "kamoteng kahoy")
print(fruit_basket)
fruit_basket.pop()
fruit_basket.remove("kamoteng kahoy")
print(fruit_basket)
print(fruit_basket[0:3])
"""
    },

    "Activity 23: List with While Loop": {
        "lesson": (
            "=== CONCEPT: INTERACTIVE LISTS ===\n"
            "Combining While loops, Lists, and If statements. The loop keeps running and appending data.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It categorizes anime titles into lists based on user input."
        ),
        "code": """
shonen = []
korean = []
isekai = []
adverture = []
fantasy = []

while True:
    answer = input("Type 'yes' to add anime, 'exit' to finish: ").lower()
    if answer == 'exit':
        break
    elif answer == 'yes':
        print("1 shonen \\n2 korean \\n3 isekai \\n4 adventure \\n5 fantasy")
        choice = int(input("input --->  "))
        if choice == 1:
            title = input("title of the anime? ")
            shonen.append(title)
            print("list of shonen:", shonen)
    else:
        print("invalid input")
"""
    },

    "Activity 24: Mini Jeepney Simulator": {
        "lesson": (
            "=== CONCEPT: SIMULATING A REAL-WORLD SYSTEM ===\n"
            "Combining Lists, While loops, and If statements to track passengers and fares.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It acts as a jeepney system where you can add passengers, remove them, and calculate the fare."
        ),
        "code": """
route = ["Terminal", "Perez Park", "Pacific Mall"]
passenger = []
SEATS = 6
FARE = 13
total = 0

while True:
    print("\\nSAKAY:", passenger, "| Seats:", len(passenger), "/", SEATS)
    print("1 Sakay 2 Priority 3 Para po 4 Baba sa pinto 5 Baba sa harap 6 Seat check 7 Balikan 8 Exit")
    choice = input("Choice:  ")

    if choice == "1":
        if len(passenger) < SEATS:
            name = input("Name:  ")
            passenger.append(name)
            total += FARE
            print(name, "boarded at the back.")
        else:
            print("PUNO NA NGANI")
    elif choice == "8":
        print("total fare today:", total)
        break
    else:
        print("Choice not fully simulated in this snippet.")
"""
    },

    "Activity 25: Creating Functions": {
        "lesson": (
            "=== CONCEPT: FUNCTIONS ===\n"
            "A function is a reusable block of code. 'def' defines it, 'return' sends a value back.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It defines a function to draw a triangle and a function to add two numbers."
        ),
        "code": """
def taga_triangle(number):
    for x in range(number, 0, -1):
        for y in range(1, x + 1):
            print("*", end=" ")
        print()

def sum(x, y):
    return x + y

taga_triangle(5)
print("Sum of 30 and 2 is:", sum(30, 2))
"""
    },

    "Activity 26: Mini Menu Using Functions": {
        "lesson": (
            "=== CONCEPT: COMBINING FUNCTIONS ===\n"
            "A mini-program inside your main program! It uses functions to create a functional calculator.\n\n"
            "WHAT THIS CODE DOES:\n"
            "It presents a menu where you can draw triangles or calculate factorials."
        ),
        "code": """
def taga_triangle(number):
    for x in range(number, 0, -1):
        for y in range(1, x + 1):
            print("*", end=" ")
        print()

def sum(x, y):
    return x + y

def my_factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * my_factorial(n - 1)

while True:
    print("\\nMINI MENU\\n1 - Triangle\\n2 - SUM\\n4 - Factorial\\n5 - Exit")
    choose = int(input("Which option to go ---> "))

    if choose == 1:
        size = int(input("SIZE NG TRIANGLE --->  "))
        taga_triangle(size)
    elif choose == 2:
        num1 = int(input("number 1 ---->  "))
        num2 = int(input("number 2 ---->  "))
        print(f"the sum of {num1} and {num2} is {sum(num1, num2)}")
    elif choose == 4:
        num = int(input("input any number ---> "))
        print("The factorial of", num, "is", my_factorial(num))
    elif choose == 5:
        print("System Exit")
        break
"""
    }
}

CHALLENGES = {
    "Challenge 1: Placeholder": {
        "lesson": "This is where your Code Challenge 1 will go.",
        "code": """
print("Challenge 1 placeholder")
"""
    }
}


GITHUB_URL = "https://github.com/marbertrobledo7" 




def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nPress Enter to return...")

def run_lesson(title, lesson_data):
    """Executes the lesson explanation, then runs the code."""
    clear_screen()
    
   
    print("="*65)
    print(f"TOPIC: {title}")
    print("="*65)
    print(lesson_data["lesson"])
    print("="*65)
    

    print("\nHere is the Python code for this topic:")
    print("-" * 65)
    print(lesson_data["code"].strip())
    print("-" * 65)
    
    proceed = input("\nDo you want to run this program now? (y/n): ").lower()
    if proceed != 'y':
        return


    print("\n" + "="*65)
    print("PROGRAM OUTPUT:")
    print("="*65)
    try:
        exec(lesson_data["code"])
    except Exception as e:
        print(f"\n[!] ERROR: {e}")
        print("The program encountered an error while running.")
    
    print("\n" + "="*65)
    
   
    save_choice = input("Do you want to save this code as a .py file for your GitHub? (y/n): ").lower()
    if save_choice == 'y':
        safe_filename = title.replace(" ", "_").replace(":", "").replace("(", "").replace(")", "") + ".py"
        try:
            with open(safe_filename, "w") as file:
                file.write(f'"""\n{lesson_data["lesson"]}\n"""\n\n')
                file.write(lesson_data["code"])
            print(f"[+] Successfully saved as '{safe_filename}'")
        except Exception as e:
            print(f"[!] Failed to save file: {e}")
            
    pause()

def display_category_menu(category_name, data_dict):
    """Dynamically generates a menu based on the dictionary keys."""
    while True:
        clear_screen()
        print("="*65)
        print(f"   {category_name.upper()} MENU")
        print("="*65)
        
        items = list(data_dict.keys())
        
        for index, title in enumerate(items, 1):
            print(f"{index}. {title}")
        print("0. Back to Main Menu")
        print("="*65)
        
        choice = input(f"Select an option (0-{len(items)}): ")
        
        if choice == '0':
            break
        elif choice.isdigit() and 1 <= int(choice) <= len(items):
            selected_title = items[int(choice) - 1]
            selected_data = data_dict[selected_title]
            run_lesson(selected_title, selected_data)
        else:
            print("\nInvalid input. Please try again.")
            time.sleep(1)


def display_main_menu():
    while True:
        clear_screen()
        print("="*65)
        print("   ITCS102: FUNDAMENTALS OF COMPUTER PROGRAMMING")
        print("   Final Project - Interactive Learning System")
        print("="*65)
        print("1. View Activities (Lessons & Code)")
        print("2. View Code Challenges")
        print("3. Run Quick Custom Python Code")
        print("4. Open GitHub Repository")  
        print("0. Exit Program")
        print("="*65)

        choice = input("Select an option: ")

        if choice == '1':
            display_category_menu("Activities", ACTIVITIES)
        elif choice == '2':
            display_category_menu("Code Challenges", CHALLENGES)
        elif choice == '3':
            clear_screen()
            print("=== RUN CUSTOM PROGRAM ===")
            print("Type a single line of Python code to run.")
            user_code = input(">>> ")
            try:
                exec(user_code)
            except Exception as e:
                print(f"Error: {e}")
            pause()
        elif choice == '4':
            clear_screen()
            print("Opening GitHub Repository...")
            webbrowser.open(GITHUB_URL)
            time.sleep(2) 
        elif choice == '0':
            print("\nExiting program. Good luck with your submission!")
            break
        else:
            print("\nInvalid input. Please select 0-4.")
            time.sleep(1)

if __name__ == "__main__":
    display_main_menu()