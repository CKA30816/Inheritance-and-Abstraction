class Person( object ):


    def __init__( self, name, idnumber ):
        self.name = name
        self.idnumber = idnumber

    def display(self):
        print(self.name)
        print(self.idnumber)
        print("$" + str(self.salary))

class Employee( Person ):
        def __init__( self, name, idnumber, salary, post ):
                self.salary = salary
                self.post = post

                Person.__init__( self, name, idnumber )

a = Employee('Ayaan Prabhu', 5223781, 50000, "Intern")
a.display()