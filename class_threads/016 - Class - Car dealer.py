class Car:
    def __init__(self, serial_number, make, model, year, price):
        self.serial_number = serial_number
        self.make = make
        self.model = model
        self.year = year
        self.price = price
    
    def __str__(self):
        return f"{self.year} {self.make} {self.model} (SN: {self.serial_number}) - ${self.price}"

class CarDealership:
    def __init__(self, name):
        self.name = name
        self.inventory = {}
    
    def add_car(self, car):
        if car.serial_number in self.inventory:
            print("Car with this serial number already exists!")
        else:
            self.inventory[car.serial_number] = car
            print(f"Car added: {car}")
    
    def sell_car(self, serial_number):
        if serial_number in self.inventory:
            sold_car = self.inventory.pop(serial_number)
            print(f"Car sold: {sold_car}")
            return sold_car
        else:
            print("Car not found in inventory!")
            return None
    
    def show_inventory(self):
        if not self.inventory:
            print("No cars in inventory.")
        else:
            print(f"Inventory of {self.name}:")
            for car in self.inventory.values():
                print(car)

# Example Usage
dealership = CarDealership("Super Cars")
car1 = Car("123ABC", "Toyota", "Camry", 2022, 25000)
car2 = Car("456DEF", "Honda", "Civic", 2023, 23000)

dealership.add_car(car1)
dealership.add_car(car2)
dealership.show_inventory()
dealership.sell_car("123ABC")
dealership.show_inventory()
