class car:
    def __init__(self, color, make, model, year, cost, new, preowned, mileage, datearrived, feature, serialnumber):
        self.color = color
        self.make = make
        self.model = model
        self.year = year
        self.cost = cost
        self.new = new
        self.preowned = preowned
        self.mileage = mileage
        self.datearrived = datearrived
        self.feature = feature
        self.serialnumber = serialnumber
        self.speed = 0


    def viewinfo(self):
        print("Make:", self.make)
        print("Model:", self.model)
        print("Year made:", self.year)
        print("Color:", self.color)
        print("Cost:", self.cost)
        print("New:", self.new)
        print("Preowned:", self.preowned)
        print("Mileage:", self.mileage)
        print("Date arrived:", self.datearrived)
   
    def viewcost(self):
        print("Cost:", self.cost)


    def special(self):
        print("Special Feature:", self.feature)


    def low(self):
        if self.mileage <= 50000:
            print("The", self.make, self.model, "has low mileage.")


    def speed_up(self, increment):
        print("The", self.make, self.model, "speeds up by", increment, "mph.")
        self.speed += increment


class SportsCar(car):
    def __init__(self, color, make, model, year, cost, new, preowned, mileage, datearrived, feature, serialnumber, top_speed):
        super().__init__(color, make, model, year, cost, new, preowned, mileage, datearrived, feature, serialnumber)
        self.top_speed = top_speed
        self.type = "Sports Car"
        self.stickshift = True

    def viewinfo(self):
        super().viewinfo()
        print("Top Speed:", self.top_speed)
    
    def speed_up(self, increment):
        print("The", self.make, self.model, "speeds up by", increment *10, "mph.")
        self.speed += increment * 10


class luxurycar(car):
    def __init__(self, color, make, model, year, cost, new, preowned, mileage, datearrived, feature, serialnumber, luxury_feature):
        super().__init__(color, make, model, year, cost, new, preowned, mileage, datearrived, feature, serialnumber)
        self.luxury_feature = luxury_feature
        self.type = "Luxury Car"
        self.stickshift = False

    def viewinfo(self):
        super().viewinfo()
        print("Luxury Feature:", self.luxury_feature)
    

class FSDCar(car):
    def __init__(self, color, make, model, year, cost, new, preowned, mileage, datearrived, feature, serialnumber, fsd_feature):
        super().__init__(color, make, model, year, cost, new, preowned, mileage, datearrived, feature, serialnumber)
        self.fsd_feature = fsd_feature
        self.type = "FSD Car"
        self.stickshift = False
        self.autonomous = True

    def viewinfo(self):
        super().viewinfo()
        print("FSD Feature:", self.fsd_feature)
    




class DealerShip:
    def __init__(self, Address, Owner, Empoly, phone, name, good, decent, bad, shops, made):
        self.Address = Address
        self.Owner = Owner
        self.Empoly = Empoly
        self.phone = phone
        self.name = name
        self.good = good
        self.decent = decent
        self.bad = bad
        self.shops = shops
        self.made = made
        self.garage = {}


    def dealerinfo(self):
        print("Name:", self.name)
        print("Owner:", self.Owner)
        print("Address:", self.Address)
        print("phone:", self.phone)
        print("made:", self.made)
        print("shops:", self.shops)
        print("Empoly:", self.Empoly)
        print("good:", self.good)
        print("decent:", self.decent)
        print("bad:", self.bad)


    def addcar(self, newcar):
        self.garage[newcar.serialnumber] = newcar


    def viewgarage(self):
        j = 0
        for newcar in self.garage:
            j = j+1
            print(j, ".")
            self.garage[newcar].viewinfo()
            print("\n")


    def sellcar(self, serialnumber):
            self.garage.pop(serialnumber)




    def service_maintenance(self, repairs):
        print("you have to repair the", repairs, "every once in a while.")


    def hold(self, carnumber):
        print("car number", carnumber, "is on hold.")


class Agents:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email


class customers:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def testDrive(self, car):
        print("The customer", self.name, "is test driving the car.", car.viewinfo())



customerList = []
agentList = []

dealership1 = DealerShip(123, 123, 123, 123, 123, 123, 123, 123, 123, 123)


car1 = car("blue", "Toyota", "RAV4", 2010, "$5,484", "no", "no", 1700, 2016, "Panoramic glass roof", "3245y234r")
dealership1.addcar(car1)

car3 = SportsCar("yellow", "Porsche", "911", 2020, "$99,000", "yes", "no", 0, 2020, "Sport Chrono Package", "porsche911")
dealership1.addcar(car3)

car2 = car("red", "Nissan", "Frontier", 2014, "$5,594", "no", "yes", 900000, 2019, "12V Power Outlet", "uyte68o07")
dealership1.addcar(car2)

print("Display all cars in my Lot\n")
dealership1.viewgarage()

input("Press Enter to test drive car2...")

customer1 = customers("Nithesh", "1234567890", "nit@gmail.com")
customerList.append(customer1)  

customer1.testDrive(car2)

input("Press Enter to sell car2...")
dealership1.sellcar("uyte68o07")
print("\n")
input("Press Enter to view garage after selling car2...")
dealership1.viewgarage()

input("Press Enter to service and maintain car1...")
dealership1.service_maintenance("oil", customerid, carid)
dealership1.hold(2)



