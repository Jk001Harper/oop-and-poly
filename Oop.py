# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

    def turn_on(self):
        return f"{self.device_info()} is now ON."

    def turn_off(self):
        return f"{self.device_info()} is now OFF."


# Derived class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        # Call parent constructor
        super().__init__(brand, model)
        self.os = os
        self.__storage = storage   # encapsulated attribute (private with __)

    # Getter for storage
    def get_storage(self):
        return self.__storage

    # Setter for storage
    def upgrade_storage(self, new_storage):
        if new_storage > self.__storage:
            self.__storage = new_storage
            return f"Storage upgraded to {self.__storage}GB."
        else:
            return "New storage must be greater than current storage."

    # Polymorphic method
    def device_info(self):
        return f"{self.brand} {self.model} running {self.os} with {self.__storage}GB storage."

    # Extra method
    def make_call(self, number):
        return f"Calling {number} from {self.device_info()}."


# Another subclass to show polymorphism
class Tablet(Device):
    def __init__(self, brand, model, stylus_support):
        super().__init__(brand, model)
        self.stylus_support = stylus_support

    def device_info(self):
        support = "with stylus support" if self.stylus_support else "without stylus support"
        return f"{self.brand} {self.model} Tablet {support}."


# Example usage
if __name__ == "__main__":
    phone = Smartphone("Samsung", "Galaxy S23", "Android", 128)
    tablet = Tablet("Apple", "iPad Pro", True)

    print(phone.turn_on())
    print(phone.device_info())
    print(phone.make_call("+254700123456"))
    print(phone.upgrade_storage(256))
    print(phone.device_info())

    print("\nTablet Info:")
    print(tablet.device_info())
    print(tablet.turn_off())
