import os

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(text):
    print("=" * 40)
    print(f" {text}")
    print("=" * 40)

def get_input(prompt):
    return input(f"{prompt}: ").strip()
    
def pause():
    input("\nPress Enter to continue...")