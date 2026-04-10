import json
import os
import re

FILE_NAME = "contacts.json"


# ---------- Utility Functions ----------
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_contacts(contacts):
    with open(FILE_NAME, "w") as f:
        json.dump(contacts, f, indent=4)


def is_valid_phone(phone):
    return re.fullmatch(r"\d{10}", phone) is not None


def is_valid_email(email):
    return re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email) is not None


# ---------- CRUD Operations ----------
def add_contact(contacts, name, phone, email, category):
    if not is_valid_phone(phone):
        print(f'Error: "{phone}" is not a valid phone number')
        return

    if not is_valid_email(email):
        print(f'Error: "{email}" is not a valid email')
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "category": category
    })

    save_contacts(contacts)
    print("Contact added successfully!")


def view_contacts(contacts, filter_by=None):
    result = contacts

    if filter_by:
        result = [c for c in contacts if filter_by.lower() in c["category"].lower()
                  or filter_by.lower() in c["name"].lower()]

    if not result:
        print("No contacts found.")
        return

    category_map = {}
    for c in result:
        category_map.setdefault(c["category"], []).append(c)

    for category, people in category_map.items():
        print(f"\n📁 {category} Contacts ({len(people)})")
        print("-" * 30)
        for p in people:
            print(f"👤 {p['name']} 📞 {p['phone']} ✉ {p['email']}")


def edit_contact(contacts, name):
    for c in contacts:
        if c["name"].lower() == name.lower():
            print("Leave blank to keep old value")

            new_phone = input("New phone: ")
            if new_phone:
                if not is_valid_phone(new_phone):
                    print("Invalid phone!")
                    return
                c["phone"] = new_phone

            new_email = input("New email: ")
            if new_email:
                if not is_valid_email(new_email):
                    print("Invalid email!")
                    return
                c["email"] = new_email

            new_category = input("New category: ")
            if new_category:
                c["category"] = new_category

            save_contacts(contacts)
            print("Contact updated!")
            return

    print("Contact not found!")


def delete_contact(contacts, name):
    new_contacts = [c for c in contacts if c["name"].lower() != name.lower()]

    if len(new_contacts) == len(contacts):
        print("Contact not found!")
        return

    save_contacts(new_contacts)
    print("Contact deleted!")


def export_contacts(contacts):
    with open("report.txt", "w") as f:
        for c in contacts:
            f.write(f"{c['name']} | {c['phone']} | {c['email']} | {c['category']}\n")

    print("Exported to report.txt")


# ---------- CLI Loop ----------
def main():
    contacts = load_contacts()

    while True:
        command = input("\nEnter command: ").strip()

        if command.upper().startswith("ADD"):
            parts = command.split()
            if len(parts) < 5:
                print("Invalid ADD format")
                continue

            _, name, phone, email, category = parts
            add_contact(contacts, name, phone, email, category)

        elif command.upper().startswith("VIEW"):
            parts = command.split()
            if len(parts) > 1:
                view_contacts(contacts, parts[1])
            else:
                view_contacts(contacts)

        elif command.upper().startswith("EDIT"):
            parts = command.split()
            if len(parts) < 2:
                print("Provide name to edit")
                continue
            edit_contact(contacts, parts[1])

        elif command.upper().startswith("DELETE"):
            parts = command.split()
            if len(parts) < 2:
                print("Provide name to delete")
                continue
            delete_contact(contacts, parts[1])

        elif command.upper() == "EXPORT":
            export_contacts(contacts)

        elif command.upper() == "EXIT":
            break

        else:
            print("Invalid command!")


if __name__ == "__main__":
    main()