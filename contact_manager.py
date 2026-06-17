import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []
    return []


# Save contacts to JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add contact
def add_contact(contacts):
    print("\n--- Add Contact ---")

    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("✅ Contact Added Successfully!")


# View contacts
def view_contacts(contacts):
    print("\n--- Contact List ---")

    if not contacts:
        print("No contacts found.")
        return

    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("-" * 30)
        print(f"Name    : {contact['name']}")
        print(f"Phone   : {contact['phone']}")
        print(f"Email   : {contact['email']}")
        print(f"Address : {contact['address']}")


# Search contact
def search_contact(contacts):
    print("\n--- Search Contact ---")

    search_name = input("Enter Name to Search: ").lower()

    found = False

    for contact in contacts:
        if search_name in contact["name"].lower():
            print("\nContact Found")
            print("-" * 30)
            print(f"Name    : {contact['name']}")
            print(f"Phone   : {contact['phone']}")
            print(f"Email   : {contact['email']}")
            print(f"Address : {contact['address']}")
            found = True

    if not found:
        print("❌ Contact not found.")


# Update contact
def update_contact(contacts):
    print("\n--- Update Contact ---")

    name = input("Enter Name to Update: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:

            print("\nLeave field blank to keep old value.")

            new_phone = input(f"Phone ({contact['phone']}): ")
            new_email = input(f"Email ({contact['email']}): ")
            new_address = input(f"Address ({contact['address']}): ")

            if new_phone:
                contact["phone"] = new_phone

            if new_email:
                contact["email"] = new_email

            if new_address:
                contact["address"] = new_address

            save_contacts(contacts)

            print("✅ Contact Updated Successfully!")
            return

    print("❌ Contact not found.")


# Delete contact
def delete_contact(contacts):
    print("\n--- Delete Contact ---")

    name = input("Enter Name to Delete: ").lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            save_contacts(contacts)

            print("✅ Contact Deleted Successfully!")
            return

    print("❌ Contact not found.")


# Main Menu
def main():
    contacts = load_contacts()

    while True:
        print("\n")
        print("=" * 40)
        print(" CONTACT MANAGEMENT SYSTEM ")
        print("=" * 40)
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_contact(contacts)

        elif choice == "2":
            view_contacts(contacts)

        elif choice == "3":
            search_contact(contacts)

        elif choice == "4":
            update_contact(contacts)

        elif choice == "5":
            delete_contact(contacts)

        elif choice == "6":
            print("\nThank you for using Contact Management System!")
            break

        else:
            print("❌ Invalid Choice. Please try again.")


if __name__ == "__main__":
    main()