import json
import os

contacts = []

FILE_NAME = "contacts.json"

types = ["Family","Personal","Work","Other"]

def load_contacts():
    global contacts
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            contacts = json.load(f)

def save_contacts():
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)

def menu():
    print("Welcome to Address Book, choose what you want:")
    print("1. Add new contact.")
    print("2. Search by name.")
    print("3. Search by number.")
    print("4. Delete contact by name.")
    print("5. Delete contact by number.")
    print("6. Show all contacts.")
    print("7. Exit")
    choice = input("Please enter your choice: ")
    return choice

def add_contact():
    name=input("Enter contact name: ").capitalize().strip()
    type=input("Enter contact type [Family, Personal, Work, Other]: ").capitalize().strip()
    if type not in types:
        print("Not Identified, Type will automatically be Other")
        type = "Other"
    numbers = []
    while True:
        try:
            ask = int(input("How many numbers the contacts has?"))
            for i in range(ask):
                i += 1
                number = int(input(f"Number {i} "))
                exists=False
                for contact in contacts:
                    for d in contact["Numbers"]:
                        if number in d.values():
                            exists=True
                            continue
                for d in numbers:
                    if number in d.values():
                        exists=True
                        continue
                if exists:
                    print("Already exists, skipped")
                    continue
                numbers.append({f"Number {i}": number})
            while True:
                c = input("Type 'done' if you are done.: ").strip().lower()
                if c == "done":
                    break
                elif c != "done":
                    print("please enter 'done'")
            if c == "done":
                break
        except ValueError:
            print("enter a valid number")
        continue
    if len(numbers)==0:
        print("No valid numbers added. Contact not saved.")
        return
    contacts.append({"name": name, "type": type, "Numbers": numbers})
    save_contacts()
    print("Contact added successfully.")

def search_by_name():
    name_search = input("Enter name to search: ").strip().lower()
    found = False
    for c in contacts:
        if name_search in c["name"].lower():
            print(c)
            found= True
    if found== False :
        print("No contact found.")

def search_by_number():
    try:
        number_search=int(input("Enter the number: "))
        found=False
        for contact in contacts:
            for c in contact["Numbers"]:
                if number_search in c.values():
                    print(contact)
                    found=True
        if not found:
            print("No contact")
    except ValueError:
        print("enter valid number")

def delete_by_name():
    name_search = input("Enter name to search: ").strip().lower()
    found=False
    for c in contacts:
        if name_search in c["name"].lower():
            contacts.remove(c)
            save_contacts()
            print("Contact deleted")
            found=True
    if not found:
        print("No contact found.")

def delete_by_number():
    try:
        number_delete = int(input("Enter the number: "))
        found=False
        for contact in contacts:
            for c in contact["Numbers"]:
                if number_delete in c.values():
                    contacts.remove(contact)
                    save_contacts()
                    print("Contact deleted")
                    found=True
            if found:
                break
        if not found:
            print("No contact")
    except ValueError:
        print("enter valid number")

def show_all_contacts():
    if len(contacts)==0:
        print("No contacts stored")
    else:
        print("All contacts:")
        for contact in contacts:
            print(contact)

load_contacts()

while True:
    choice=menu()
    if choice=="1":
        add_contact()
    elif choice=="2":
        search_by_name()
    elif choice=="3":
        search_by_number()
    elif choice=="4":
        delete_by_name()
    elif choice=="5":
        delete_by_number()
    elif choice=="6":
        show_all_contacts()
    elif choice=="7":
        print("Exiting program. Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number from 1 to 7.")