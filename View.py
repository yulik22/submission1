class View:
    def show_menu(self):
        print("\n--- Menu ---")
        print("1. Add Person")
        print("2. Show List")
        print("3. Exit")
        return input("Choose option: ")

    def get_person_details(self):
        name = input("Enter Name: ")
        address = input("Enter Address: ")
        phone = input("Enter Phone Number: ")
        return name, address, phone

    def show_people(self, people_list):
        print("\n--- Contact List ---")
        if not people_list:
            print("List is empty.")
        else:
            for person in people_list:
                print(person)
        print("--------------------")