import os

# Define the file where contacts will be stored
CONTACTS_FILE = "contacts.txt"

# Function to initialize the contacts file if it doesn't exist
def initialize_file():
    if not os.path.exists(CONTACTS_FILE):
        with open(CONTACTS_FILE, "w") as file:
            file.write("Name|Phone|Email|Address\n")

# Function to add a new contact
def add_contact(name, phone, email, address):
    with open(CONTACTS_FILE, "a") as file:
        file.write(f"{name}|{phone}|{email}|{address}\n")
    print("Contact {name} added successfully!")

# Function to display all contacts
def view_contacts():
    with open(CONTACTS_FILE, "r") as file:
        contacts = file.readlines()
        if len(contacts) <= 1:
            print("No contacts found.")
            return
        
        for contact in contacts:
            print(" | ".join(contact.strip().split("|")))

# Function to search for a contact by name
def search_contact(name):
    with open(CONTACTS_FILE, "r") as file:
        for line in file:
            if line.strip().split("|")[0].lower() == name.lower():
                print("Contact found:")
                print(" | ".join(line.strip().split("|")))
                return
    print("Contact not found.")

# Function to update an existing contact
def update_contact(name, new_phone, new_email, new_address):
    updated = False
    contacts = []
    with open(CONTACTS_FILE, "r") as file:
        for line in file:
            contact_data = line.strip().split("|")
            if contact_data[0].lower() == name.lower():
                contacts.append(f"{name}|{new_phone}|{new_email}|{new_address}\n")
                updated = True
            else:
                contacts.append(line)
    
    with open(CONTACTS_FILE, "w") as file:
        file.writelines(contacts)
    
    if updated:
        print(f"Contact {name} updated successfully!")
    else:
        print("Contact not found.")

# Function to delete a contact
def delete_contact(name):
    deleted = False
    contacts = []
    with open(CONTACTS_FILE, "r") as file:
        for line in file:
            contact_data = line.strip().split("|")
            if contact_data[0].lower() == name.lower():
                deleted = True
            else:
                contacts.append(line)
    
    with open(CONTACTS_FILE, "w") as file:
        file.writelines(contacts)
    
    if deleted:
        print("Contact {name} deleted successfully!")
    else:
        print("Contact not found.")

# Main program loop
def main():
    initialize_file()
    while True:
        print("\nContact Book Menu:")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == "1":
            name = input("Enter Name: ")
            phone = input("Enter Phone: ")
            email = input("Enter Email: ")
            address = input("Enter Address: ")
            add_contact(name, phone, email, address)
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            name = input("Enter Name to Search: ")
            search_contact(name)
        elif choice == "4":
            name = input("Enter Name to Update: ")
            new_phone = input("Enter New Phone: ")
            new_email = input("Enter New Email: ")
            new_address = input("Enter New Address: ")
            update_contact(name, new_phone, new_email, new_address)
        elif choice == "5":
            name = input("Enter Name to Delete: ")
            delete_contact(name)
        elif choice == "6":
            print("Exiting Contact Book. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
