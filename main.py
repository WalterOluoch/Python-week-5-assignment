
#ASSIGNMENT 1
class Smartphone:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"


class GamingPhone(Smartphone):
    def __init__(self, brand, model, gpu):
        super().__init__(brand, model)
        self.gpu = gpu

    def info(self):  # polymorphism
        return f"{super().info()} with {self.gpu} GPU"


# Example usage
phone1 = Smartphone("Nokia", "3310")
phone2 = GamingPhone("Asus", "ROG", "Adreno")

print(phone1.info())
print(phone2.info())


#ASSIGNMENT 2
class Vehicle:
    def move(self):
        pass  # placeholder, each child will override


class Car(Vehicle):
    def move(self):
        print("Driving")


class Plane(Vehicle):
    def move(self):
        print("Flying")


class Boat(Vehicle):
    def move(self):
        print("Sailing")


# Example usage
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()

