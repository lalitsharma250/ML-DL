import copy

# Address class
class Address:
    # Constructor
    def __init__(self, city):
        self.city = city


# Person class (customizing shallow/deep copy behavior)
class Person:
    # Constructor
    def __init__(self, name, address):
        self.name = name
        self.address = address

    # __copy__ is called by copy.copy(obj)
    def __copy__(self):
        # Creating a new Person object
        cloned = Person(self.name, self.address)

        # Returning cloned Person (Address reference is shared -> shallow)
        return cloned

    # __deepcopy__ is called by copy.deepcopy(obj)
    def __deepcopy__(self, memo):
        # Creating a deep-copied Address first
        new_address = Address(self.address.city)

        # Creating a new Person with a new Address (independent -> deep)
        cloned = Person(self.name, new_address)

        # Returning fully cloned object
        return cloned


def main():
    # Creating original objects
    address = Address("Mumbai")
    person = Person("Rahul", address)

    # Shallow cloning (uses __copy__)
    shallow_clone = copy.copy(person)

    # Deep cloning (uses __deepcopy__)
    deep_clone = copy.deepcopy(person)

    # Modifying nested object using shallow clone
    shallow_clone.address.city = "New Delhi"
    shallow_clone.name = "Himish"

    # Output check after shallow clone modification
    print("After shallow clone modification:")
    print(person.name + " lives in " + person.address.city)
    print(shallow_clone.name + " lives in " + shallow_clone.address.city)
    print(deep_clone.name + " lives in " + deep_clone.address.city)

    # Modifying nested object using deep clone
    deep_clone.address.city = "Bangalore"

    # Output check after deep clone modification
    print("\nAfter deep clone modification:")
    print(person.name + " lives in " + person.address.city)
    print(shallow_clone.name + " lives in " + shallow_clone.address.city)
    print(deep_clone.name + " lives in " + deep_clone.address.city)


if __name__ == "__main__":
    main()