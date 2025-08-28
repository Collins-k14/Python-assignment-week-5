# Parent class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def start_engine(self):
        print(f"{self.brand} {self.model}'s engine is starting...")

    def stop_engine(self):
        print(f"{self.brand} {self.model}'s engine is stopping...")

# Child class
class Car(Vehicle):
    def __init__(self, brand, model, color, speed):
        super().__init__(brand, model)  # Call parent constructor
        self.color = color
        self.__speed = speed  # Encapsulation: private attribute

    # Method to display car details
    def display_info(self):
        print(f"Car: {self.brand} {self.model}, Color: {self.color}, Speed: {self.__speed} km/h")

    # Getter and setter for speed (encapsulation)
    def get_speed(self):
        return self.__speed
    
    def set_speed(self, new_speed):
        if new_speed > 0:
            self.__speed = new_speed
            print(f"Speed updated to {self.__speed} km/h")
        else:
            print("Speed must be positive!")

    # Polymorphism: overriding start_engine()
    def start_engine(self):
        print(f"{self.brand} {self.model} is roaring to life!")

# Create objects
car1 = Car("Toyota", "Corolla", "Red", 180)
car2 = Car("Tesla", "Model S", "Black", 250)

# Use methods
car1.display_info()
car1.start_engine()
car1.set_speed(200)
print(f"Current speed: {car1.get_speed()} km/h\n")

car2.display_info()
car2.start_engine()
