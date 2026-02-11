import os
import re

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def normalize_text(text):
    return re.sub(r"[^a-z0-9]", "", text.lower().strip())

def format_name(name):
    return name.replace("-", " ").title()

def get_silhouette(name):
    return " ".join("_" for _ in name)

def print_divider():
    print("\n" + "-" * 40 + "\n")
    
def ask_play_again():
    choice = input("\nPlay again? (y/n): ").lower()
    return choice == "y"
