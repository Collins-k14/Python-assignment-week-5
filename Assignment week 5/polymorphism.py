# Base class
class Vehicle:
    def move(self):
        print("This vehicle moves in some way")

# Subclass: Car
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Subclass: Bicycle
class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚴")

# Create objects
vehicles = [Car(), Plane(), Boat(), Bicycle()]

# Demonstrate polymorphism
for v in vehicles:
    v.move()
