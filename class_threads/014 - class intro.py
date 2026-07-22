class Car:
    def __init__(self, make, model, year, color, type, speed = 0):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.type = type
        self.speed = speed

    def displayCar(self):
        print("Make: ", self.make)
        print("Model: ", self.model)            
        print("Year: ", self.year)
        print("Color: ", self.color)
        print("Type: ", self.type)
        print("Speed: ", self.speed)

    def ChangeColor(self, newColor):
        self.color = newColor
        print("Color changed to: ", self.color)

    def displaycolor(self):
        print("Make: ", self.make)
        print("Color: ", self.color)

    def speedUp(self, increment):
        self.speed += increment
        print("Speed increased by: ", increment)

listofCars = []


def main():
    car1 = Car("Toyota", "Corolla", 2015, "Red", "Sedan")
    listofCars.append(car1)

    car2 = Car("Honda", "Civic", 2016, "Black", "Sedan", 100)
    listofCars.append(car2)

    car3 = Car("Ford", "Fiesta", 2017, "White", "Hatchback", 200)
    listofCars.append(car3)

    car4 = Car("Audi", "A4", 2017, "Green", "Sedan", 200)
    listofCars.append(car4)

    print("\n\n\n")
    print("List of Cars: ")

    for mycar in listofCars:
        mycar.displayCar()
        print("\n")

    input("Press Enter to change color of car2 and speed up car2...")

    car2.ChangeColor("Blue")

    input("Press Enter to speed up car2 by 50...")

    car2.speedUp(50)
    car2.displayCar()
    #displaycar(car2name, car2model, car2speed, car2color)

    input("Press Enter to speed up car2 by 5...")   
    car2.speedUp(5)
    car2.displayCar()

    input("Press Enter to change color of car4 and speed up car4...")

    car4.ChangeColor("Red")

    input("Press Enter to speed up car4 by 40...")

    car4.speedUp(40)
    car4.displayCar()

if __name__ == "__main__":
    main()
