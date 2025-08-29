# Base class
class Vehicle:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")


# Subclasses with different implementations of move()
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


class Boat(Vehicle):
    def move(self):
        print("Sailing ⛵")


# Example usage
if __name__ == "__main__":
    # Create objects
    my_car = Car()
    my_plane = Plane()
    my_boat = Boat()

    # Put them in a list
    vehicles = [my_car, my_plane, my_boat]

    # Polymorphism in action
    for v in vehicles:
        v.move()
