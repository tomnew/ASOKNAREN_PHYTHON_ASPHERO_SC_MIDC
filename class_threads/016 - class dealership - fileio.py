class Car:
    def __init__(self, serial_number, make, model, year, price):
        self.serial_number = serial_number
        self.make = make
        self.model = model
        self.year = year
        self.price = price
    
    def __str__(self):
        return f"{self.year} {self.make} {self.model} (SN: {self.serial_number}) - ${self.price}"

    def to_text(self):
        return f"{self.serial_number}|{self.make}|{self.model}|{self.year}|{self.price}"

    @staticmethod
    def from_text(line):
        parts = line.strip().split('|')
        if len(parts) == 5:
            return Car(parts[0], parts[1], parts[2], int(parts[3]), float(parts[4]))
        return None

class CarDealership:
    def __init__(self, name, filename="dealership_data.txt"):
        self.name = name
        self.inventory = {}
        self.filename = filename
        self.load_inventory()
    
    def add_car(self, car):
        if car.serial_number in self.inventory:
            print("Car with this serial number already exists!")
        else:
            self.inventory[car.serial_number] = car
            print(f"Car added: {car}")
            self.save_inventory()
    
    def sell_car(self, serial_number):
        if serial_number in self.inventory:
            sold_car = self.inventory.pop(serial_number)
            print(f"Car sold: {sold_car}")
            self.save_inventory()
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
    
    def save_inventory(self):
        with open(self.filename, "w") as file:
            for car in self.inventory.values():
                file.write(car.to_text() + "\n")
    
    def load_inventory(self):
        try:
            with open(self.filename, "r") as file:
                for line in file:
                    car = Car.from_text(line)
                    if car:
                        self.inventory[car.serial_number] = car
        except FileNotFoundError:
            self.inventory = {}

def get_car_input():
    serial_number = input("Enter Serial Number: ")
    make = input("Enter Make: ")
    model = input("Enter Model: ")
    year = int(input("Enter Year: "))
    price = float(input("Enter Price: "))
    return Car(serial_number, make, model, year, price)

def get_sale_input(dealership):
    serial_number = input("Enter Serial Number of car to sell: ")
    dealership.sell_car(serial_number)

# Example Usage
dealership = CarDealership("Super Cars")

while True:
    print("\nOptions:")
    print("1. Add a new car")
    print("2. Sell a car")
    print("3. View inventory")
    print("4. Exit")
    
    choice = input("Enter your choice (1-4): ").strip()
    
    if choice == "1":
        new_car = get_car_input()
        dealership.add_car(new_car)
    elif choice == "2":
        get_sale_input(dealership)
    elif choice == "3":
        dealership.show_inventory()
    elif choice == "4":
        break
    else:
        print("Invalid choice, please try again.")
