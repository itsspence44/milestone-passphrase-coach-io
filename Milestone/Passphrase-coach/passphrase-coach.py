import csv
from pathlib import Path

def load_data(filename):
    try:
        with open(filename, "r") as file:
            reader = csv.DictReader(file)
            data = list(reader)

            for row in data:
                if row["rule"] == "minimum_length":
                    row["value"] = int(row["value"])

            return data

    except FileNotFoundError:
        print("CSV file not found.")
        return []

    except (OSError, csv.Error, ValueError, KeyError):
        print("There was a problem reading the CSV file.")
        return []

csv_file = Path(__file__).with_name("passphrase_rules.csv")
rules = load_data(csv_file)

minimum_length = 15

for rule in rules:
    if rule["rule"] == "minimum_length":
        minimum_length = rule["value"]

while True:
    try:
        passphrase = input("What is your passphrase? ")

        if passphrase.lower() in ["password", "passphrase"]:
            print("That passphrase is too common. Please try another.")

        elif len(passphrase) < minimum_length:
            print("Your passphrase is too short.")
            print(f"Please use at least {minimum_length} characters.")

        else:
            print("Your passphrase meets the length requirement!")
            print("Closing program.")
            break

        print()
        choice = input("Do you want to continue? (Y/N): ")

        if choice.lower().strip() == "n":
            print("Closing program.")
            break

        elif choice.lower().strip() == "y":
            continue

        else:
            print("Please enter Y or N.")

    except EOFError:
        print("\nInput ended. Closing program.")
        break
        
import string

special_characters = string.punctuation

if any(char in special_characters for char in passphrase):
    print("Your passphrase contains a special character!")

else:
    print("Consider adding a special character like !, @, #, or &.")
