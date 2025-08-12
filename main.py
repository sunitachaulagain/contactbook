from contact import Contact
from contactbook import ContactList

class Main:
    def main():
        contact_List = ContactList()
        
        while True:
            print("\n Contact list menu")
            print("1. Add contact")
            print("2. View contacts")
            print("3. Search contact by name ")
            print("4. delete a contact by index ")
            print("5. Exit")
            
            choice = input("Enter your choice (1-5)")
            
            if choice == '1':
                name = input("Enter contact name")
                phone_number = input("Enter phone number")
                email = input("Enter email")
                contact_List.add_contact(name, phone_number, email)
                
            elif choice == '2':
                contact_List.show_contacts()
                
            elif choice == '3':
                search_name = input("enter name to search ").lower()
                contact_List.search_contact(search_name)       
            
            elif choice == '4':
                delete_contact = int(input("enter index of contact to delete")) -1
                contact_List.delete_contact(delete_contact)    
                
            elif choice == '5':
                print("Exiting contact list")
                break
            else:
                print("Invalid index")
                
    if __name__ == '__main__':
        main()                           
                
            