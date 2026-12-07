passphrase = input("What is your passphrase:")
print(passphrase)

if passphrase == "passphrase":
    print("passphrase is too simple, please enter a new passphrase that is 15 characters")

else:
    print("Enter a longer passphrase that is over 15 characters")

choice = input("Do you want to continue? (Y/N?): ")

if len(passphrase) < 15:
     print("Your passphrase is too short. Please use at least 15 characters.")

else:
    print("Your passphrase meets the length requirement.")

if choice.lower() == "N":
    print("Closing program.")

else:
    user = input("Enter a new passphrase:")
    print(user)

    choice = input("Do you want to continue? (Y/N?): ")

    if choice.lower() == "N":
        print("Closing program.")
        

    else:
        passphrase = input("Enter a passphrase: ")

choice = input ("Enter your passphrase:")

if len(choice) >=  15:
     print("You may continue:")


else: 
    print("passphrase isn't met: ")


import csv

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

    except (OSError, csv.Error, ValueError):
        print("There was a problem reading the CSV file.")
        return []


rules = load_data("passphrase_rules.csv")
print(rules)
