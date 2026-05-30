import os

import contacts
from contacts import Contact

# Main program loop
def main():
    contacts.initialize_file()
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
            contacts.add_contact(name, phone, email, address)

            newcontact = Contact(name, phone, email, address)
            newcontact.name = "Raj"
            newcontact.phone = "1234567890"
            newcontact.email = "test@gmail.com"
            newcontact.address = "123 Main St"
            
            contacts.add_contact_obj(newcontact)

        elif choice == "2":
            contacts.view_contacts()
        elif choice == "3":
            name = input("Enter Name to Search: ")
            contacts.search_contact(name)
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
