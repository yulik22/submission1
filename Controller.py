from Model import Model
from View import View

class Controller:
    def __init__(self):
        self.model = Model()
        self.view = View()

    def run(self):
        while True:
            choice = self.view.show_menu()

            if choice == '1': 
                name, address, phone = self.view.get_person_details()
                self.model.add(name, address, phone)
                print("Person added successfully!")
            
            elif choice == '2': 
                people = self.model.get_all()
                self.view.show_people(people)
            
            elif choice == '3': 
                print("Goodbye!")
                break
            
            else:
                print("Invalid option, please try again.")