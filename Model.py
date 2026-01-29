from Person import Person

class Model:
    def __init__(self):
        self.people = []

    def add(self, name, address, phone):
        new_person = Person(name, address, phone)
        self.people.append(new_person)

    def get_all(self):
        return self.people