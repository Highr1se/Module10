class Animal:
    def speak(self):
        print("Animal says: Hello")
    def display(self):
        print("My name is Frank!")
    def move(self):
        print("Running!")

class Baby(Animal):
    def speak(self):
        print("Baby says: Dad")
    def display(self):
        print("The Baby is cute")
    def move(self):
        print("Crawl")
    
class Cow(Animal):
    def speak(self):
        print("Cow says: Moo")
    def display(self):
        print("I am Black and White")
    def move(self):
        print("I Move Slow Sometimes!")

class Aardvark(Animal):
    def speak(self):
        print("Aardvark says: I Don't Make Noise!")
    def display(self):
        print("I Am Ugly Looking To Some People!")
    def move(self):
        print("I Walk Funny!")
class Person:
    def speak(self):
        print("I talk a lot!")

def animal_attributes(a):
    if not isinstance(a,Animal):
        print("Not an animal!")
        return NotImplemented
    a.speak()
    a.move()
    a.display()
animal = Animal()
baby = Baby()
cow = Cow()
aardvark = Aardvark()
person = Person()
animal_attributes(animal)
animal_attributes(baby)
animal_attributes(cow)
animal_attributes(aardvark)
animal_attributes(person)