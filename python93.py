class Parent:
    def display(self):
        print("Parent class display method")
class Child(Parent):
    def show(self):
        print("Child class display method")
obj=Child()
obj.display()  # Calls the method from Parent class
obj.show()     # Calls the method from Child class
class person:
    def __init__(self, name, id):
        self.name = name
        self.id = id
    def display(self):
        print(f"Name: {self.name}, ID: {self.id}")
class Employee(person):
    def __init__(self, name, id, salary, post):
        super().__init__(name, id)
        self.salary = salary
        self.post = post
emp=Employee("Ronith Singhvi", 17, 10000000000, "A.I. Engineer")
emp.display()  # Displays employee details
print(f"Salary: {emp.salary}, Post: {emp.post}")  # Displays salary and post
class bird:
    def __init__(self):
        print("Bird is ready")
    def whoisthis(self):
        print("Bird")
    def swim(self):
        print("Swim faster")
class Penguin(bird):
    def __init__(self):
        super().__init__()  # Calls the constructor of the parent class
        print("Penguin is ready")
    def whoisthis(self):
        print("Penguin")
    def run(self):
        print("Run faster")
# Create a Penguin object
penguin = Penguin()
penguin.whoisthis()  # Calls the overridden method in Penguin
penguin.swim()      # Calls the method from the parent class
print(penguin.run())  # Calls the method from Penguin class
print(penguin.run())  # Calls the method from Penguin class

