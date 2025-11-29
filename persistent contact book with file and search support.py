                     # persistent contact book
import time
import os
# file name to store contacts
file_name = "contact.txt"

# load contacts from file into a dictionary
contacts = {}

# laod contacts from file into a exist
if os.path.exists(file_name): 
 with open(file_name,'r') as f:
    for line  in f.readlines():
        name,phone = line.strip().split('|')
        contacts[name] = phone
    
def update_contact_file():
    with open(file_name,'w')as f:
        for name,phone in contacts.items():
            f.write(f"{name}|{phone}\n")

def add_contact():
    name = input("🔤 enter name:")
    phone = input("📞 enter phone number:")
    contacts[name] = phone
    update_contact_file()
    print(" ✅ contact added sucessfully!")

def delete_contact():
    global contacts
    name = input ("❌ enter a name to delete:")
    if name in contacts:
        del contacts[name]
        update_contact_file()
        print("🗑️ contact deleted")
    else:
        print("⚠️ contact not found")
    del contacts 


def view_contact():
    if contacts:
        print("\n🧾--------All contacts---------------")
        for name,phone in contacts.items():
            print(f"👨‍🦱 {name}=>{phone}")
        print("\n--------------------------")
    else:
        print("⚠ No contacts Found")

def search_contact():
    search = input("enter name to search:").lower()
    found = False
    print("\n----all contacts------------------------")
    for name, phone in contacts.items():
        if search in name.lower():
            print(f"{name} => {phone}")
            found = True
    if not found:
        print(" 😔 no matching contact found ")    
    print("\n----------------------------------")


while True:
    print("\n📘 contact book menu:")
    print("1. Add Contact")
    print("2. view all contacts")
    print("3. Delete contact")
    print("4. Search contact")
    print("5. Exit")
    
    choice = input("enter your choice(1-5):")
    print("\n")
    
    match choice:
        case '1': add_contact()
        case '2': view_contact()
        case '3': delete_contact()
        case '4': search_contact()
        case '5': break
        case _:print("⚠ invalid input")
    time.sleep(2)