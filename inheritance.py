class Car:
    __registrationNumber = 345
    def __init__(self, brand, color, model):
        self.brand = brand
        self.color = color
        self.model = model
        self._plateNumber = "GY13 AYJ"
    def start(self):
        print("Car started", self.__registrationNumber)

    def stop(self):
        print("Car stopped", self._plateNumber)
        
    def displayInformation(self):
        print(f"My car is a {self.brand} and it is the color {self.color}. The model is {self.model}")

class Tesla(Car):
    def __init__(self, brand, color, model, fuel, seating):
        super().__init__(brand, color, model)
        #Car.__init__(self, brand, color, model)
        self.fuel = fuel
        self.seating = seating
    def displayInformation(self):
        print(f"My car is a {self.brand} and it is the color {self.color}. The model is {self.model}. It runs on {self.fuel} and is a {self.seating} seater.") 

class Ferrari(Tesla):
    def __init__(self, brand, color, model, fuel, seating, engine):
        super().__init__(brand, color, model, fuel, seating)
        self.seating = seating
        self.engine = engine
    def displayInformation(self):
        print(f"My car is a {self.brand} and it is the color {self.color}. The model is {self.model}. It runs on {self.fuel} and is a {self.seating} seater. It has an engine of {self.engine}")
         
myCar = Car("Honda", "Red", "CRV")
print("Color:", myCar.color)

#print(myCar.__registrationNumber)
myCar.start()
myCar.stop()
myCar.displayInformation()

myTesla = Tesla("Tesla", "Grey", "Model Y", "Electric", 4)
myTesla.start()
myTesla.stop()
myTesla.displayInformation()

myFerrari = Ferrari("Ferrari", "Red", "12 Cilindri", "Premium Unleaded Gasoline", 2, "naturally aspirated V12s")
myFerrari.displayInformation()