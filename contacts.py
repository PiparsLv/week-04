import sys
import os
import json

def load_contacts(contacts_fails = 'contacts.json'):
    """Load contacts from the JSON file. If the file does not exist, return an empty list."""
    if not os.path.exists(contacts_fails):
        return []
    with open(contacts_fails, 'r', encoding='utf-8') as fails:
        return json.load(fails)

def save_contacts(saraksts_ar_kontaktiem, kontaktu_fails = 'contacts.json'):
    """Save the contacts list to the JSON file."""
    with open(kontaktu_fails, 'w', encoding='utf-8') as kkk:
        json.dump(saraksts_ar_kontaktiem,kkk, ensure_ascii=False, indent=2)

def add_contact(kontaktu_saraksts):
    """Add a new contact to the contacts list."""
    name = input("ievadiet kontakta vārdu: ")
    phone = input("ievadiet tālruņa nr.: ")
    kontaktu_saraksts.append({"name": name, "phone": phone})
    print(f"Kontakts '{name}' ir pievienots.")
    return True

if __name__ == "__main__":
    kont_saraksts = load_contacts()
    add_contact(kont_saraksts)
    save_contacts(kont_saraksts)