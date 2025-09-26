class BMW:
    def drive(self):
        print("BMW is driving smoothly.")

    def speed(self):
        print("BMW top speed: 250 km/h")


class Ferrari:
    def drive(self):
        print("Ferrari is driving aggressively.")

    def speed(self):
        print("Ferrari top speed: 330 km/h")


def test_drive(vehicle):
    vehicle.drive()
    vehicle.speed()


car1 = BMW()
car2 = Ferrari()

test_drive(car1)
test_drive(car2)
