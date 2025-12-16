class Vehicle:
    def __init__(self, fare):
        self.fare = fare

    def get_fare(self):
        return self.fare


class Bus(Vehicle):
    def total_fare(self):
        return self.fare + (self.fare * 0.1)


b = Bus(1000)
print(b.total_fare())
