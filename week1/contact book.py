# contact book
contacts = []
def add_contact():
    name = input("Enter your name:")
    phone = input("Enter phone number:")
    while not (phone.isdigit() and len(phone) == 10):
        print("Invalid Must be 10 digits.")
        phone = input("Enter 10-digit phone number: ")
        
    contacts.append({"name": name, "phone": phone})
    print("Contact added")
def view_contacts():
    if len(contacts) == 0:
        print("No contacts")
    else:
        for contact in contacts:
            print(contact["name"], "  ", contact["phone"])
def search_contact():
    search_name = input("Enter name: ").lower()
    found = False
    
    for contact in contacts:
        if search_name in contact["name"].lower():
            print("Found:", contact["name"], "  ", contact["phone"])
            found = True        
    if not found:
        print("Contact not found.")
            
while True:
    print("1.add")
    print("2.view")
    print("3.search")
    print("4.exit")

    choice = input("Enter(1-4): ")
    
    if choice == "1":
        add_contact()
    elif choice == "2":
        view_contacts()
    elif choice == "3":
        search_contact()
    elif choice == "4":
        print("exit")
        break
    else:
        print("Invalid choice")

