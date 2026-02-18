class Vehicle:
    def start(self):
        print("Vehicle started")

class Car(Vehicle):
    def __init__(self, model):
        self.model = model

car1 = Car("Sedan")
car1.start()
