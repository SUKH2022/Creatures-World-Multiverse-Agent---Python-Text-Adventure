# common.py
import time

def type_text(text, delay=0.03):
    """Print text with a typewriter effect"""
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def print_separator():
    print("\n" + "="*60 + "\n")

def make_choice(prompt, options):
    """Present the player with choices and return their selection"""
    print_separator()
    type_text(prompt)
    
    for i, option in enumerate(options, 1):
        type_text(f"{i}. {option}")
    
    while True:
        try:
            choice = int(input("\nEnter your choice (1-" + str(len(options)) + "): "))
            if 1 <= choice <= len(options):
                print_separator()
                return choice
            else:
                type_text("Please enter a valid number.")
        except ValueError:
            type_text("Please enter a number.")