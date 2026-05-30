import os

class Contact:
    def __init__(self, name, phone, email, address):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address

    def __str__(self):
        return f"{self.name}|{self.phone}|{self.email}|{self.address}"
    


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

def add_contact_obj(contact): 
    with open(CONTACTS_FILE, "a") as file:
        file.write(str(contact) + "\n")
    print(f"Contact {contact.name} added successfully!")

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