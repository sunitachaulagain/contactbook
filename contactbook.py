class ContactList:
    def __init__(self):
        self.contacts = [] # dictionary to store contacts (each as a Contact object)
        
    #adding s contact to the contact list    
    def add_contact(self, name, phone_number, email):
            contact = {
                "name" : name,
                "phone_number" : phone_number,
                "email" : email
            }
            
            self.contacts.append(contact)
            print(f"contact '{name}' added successfully.")
            
            
    #showing contacts in the contact list  
    def show_contacts(self):
        if not self.contacts:
            print("No contact available.")
            return

        for index, contact in enumerate(self.contacts):
            print(f"{index + 1}. {contact['name']}, {contact['phone_number']}, {contact['email']}")

    
    #search contact by name
    def search_contact(self, name):
        found = False
    
        for contact in self.contacts:
            if contact['name'].lower() == name.lower():
                print(f"Name : {contact['name']}, PhoneNumber : {contact['phone_number']}")
                found = True
            if not found:
                print("No contact available")
                    
    #delete a contact
    def delete_contact(self, index):
        if 0 <= index < len(self.contacts):
            remove_contact = self.contacts.pop(index)
            print(f"Deleted contact = {remove_contact['name']}")        
        else :
            print("Invalid contact index")
             