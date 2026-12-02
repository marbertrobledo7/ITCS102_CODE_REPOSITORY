import os
import time

# ==========================================
# 1. YOUR DATA (PASTE YOUR CODES HERE)
# ==========================================
# Just paste your code inside the triple quotes """code here"""
# Make sure to indent the code correctly inside the quotes if needed, 
# but triple quotes handle most formatting well.

ACTIVITIES = {
    "Activity 1: Hello World": """
print("Hello, World!")
print("Welcome to Python Programming.")
""",
    "Activity 2: Integer and Float Variables": """
# integer variable
age = 17

# float variable
myWeight = 70

# String
myName = "Marbert Mapagmahal Robledo"

# BOOLEAN VARIABLE
ismyfriendspongebob = True

print("my age is", age)
print("my Name is", myName)
print("is my friend spongebob", ismyfriendspongebob)
print("my weight", myWeight)
""",
    "Activity 3: Use of integer, float, string, and boolean variables": """
# integer variable
age = 17

# float variable
myWeight = 70

# String
myName = "Marbert Mapagmahal Robledo"

# BOOLEAN VARIABLE
ismyfriendspongebob = True

print("my age is", age)
print("my Name is", myName)
print("is my friend spongebob", ismyfriendspongebob)
print("my weight", myWeight)
""",
    "Activity 4: Python String Variable with Escape Characters.": """
godspeed = "\"you only lived once.\" Kung ikaw ay masaya tumawa ka"

print(godspeed)
""",
    "Activity 5: Use of Python Arithmetic Operators Program": """
a=67
b=76
sum=a+b
diff=a-b
print("The sum of ",a,"plus",b,"is", sum)
print("The sum of ",a,"minus",b,"is", a-b)
print("The sum of ",a,"times",b,"is", a*b)
print("The sum of ",a,"division",b,"is", a/b)
print("The sum of ",a,"floor_division",b,"is", a//b)
print("The sum of ",a,"exponent",b,"is", a**b)
print("The sum of ",a,"modules",b,"is", a%b)
""",
   "Activity 6: Python User Input, Type Conversion, and Data Types": """
 x is the name of the variable.
= is the assignment operator.
2 is the value stored inside the variable.
""",
}

CHALLENGES = {
    "Challenge 1: FizzBuzz": """

""",
    # ---> ADD YOUR CHALLENGE 3 TO 6 HERE <---
    "Challenge 6: Placeholder": """
print("This is challenge 6.")
""",
}

# ==========================================
# 2. SYSTEM FUNCTIONS (Don't change these)
# ==========================================

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    input("\nPress Enter to return...")

def run_code_from_dict(title, code_string):
    """Executes the code string and gives the option to save it to a file."""
    clear_screen()
    print("="*50)
    print(f"RUNNING: {title}")
    print("="*50)
    
    # 1. Run the code
    try:
        # We use exec() to run the multi-line string
        exec(code_string)
    except Exception as e:
        print(f"\n[!] ERROR in this code: {e}")
    
    print("\n" + "="*50)
    
    # 2. Option to save to file (Great for your required files submission)
    save_choice = input("Do you want to save this as a .py file? (y/n): ").lower()
    if save_choice == 'y':
        # Create a safe filename based on the title
        safe_filename = "".join(c if c.isalnum() else "_" for c in title) + ".py"
        try:
            with open(safe_filename, "w") as file:
                file.write(code_string)
            print(f"[+] Successfully saved as '{safe_filename}'")
        except Exception as e:
            print(f"[!] Failed to save file: {e}")
            
    pause()

def display_category_menu(category_name, data_dict):
    """Dynamically generates a menu based on the dictionary keys."""
    while True:
        clear_screen()
        print("="*50)
        print(f"   {category_name.upper()} MENU")
        print("="*50)
        
        # Get all keys (titles) and sort them
        items = list(data_dict.keys())
        
        # Display the menu dynamically
        for index, title in enumerate(items, 1):
            print(f"{index}. {title}")
        print("0. Back to Main Menu")
        print("="*50)
        
        choice = input(f"Select an option (0-{len(items)}): ")
        
        if choice == '0':
            break
        elif choice.isdigit() and 1 <= int(choice) <= len(items):
            selected_title = items[int(choice) - 1]
            selected_code = data_dict[selected_title]
            run_code_from_dict(selected_title, selected_code)
        else:
            print("\nInvalid input. Please try again.")
            time.sleep(1)

# ==========================================
# 3. MAIN PROGRAM
# ==========================================

def display_main_menu():
    while True:
        clear_screen()
        print("="*50)
        print("   ITCS102: FUNDAMENTALS OF COMPUTER PROGRAMMING")
        print("   Final Project - Interactive Menu System")
        print("="*50)
        print("1. View 27 Activities")
        print("2. View 6 Code Challenges")
        print("3. Run User-Defined Program")
        print("0. Exit Program")
        print("="*50)

        choice = input("Select an option: ")

        if choice == '1':
            display_category_menu("Activities", ACTIVITIES)
        elif choice == '2':
            display_category_menu("Code Challenges", CHALLENGES)
        elif choice == '3':
            clear_screen()
            print("=== RUN CUSTOM PROGRAM ===")
            print("Type a single line of Python code to run (e.g., print('Hello'))")
            user_code = input(">>> ")
            try:
                exec(user_code)
            except Exception as e:
                print(f"Error: {e}")
            pause()
        elif choice == '0':
            print("\nExiting program. Good luck with your submission!")
            break
        else:
            print("\nInvalid input. Please select 0-3.")
            time.sleep(1)

if __name__ == "__main__":
    display_main_menu()