class Car:
    # Constructor / initializer: runs when a new Car object is created
    def __init__(self, brand: str, horsepower: int) -> None:
        # Instance attributes: each Car object has its own brand and horsepower
        self.brand = brand
        self.horsepower = horsepower

    # Method to simulate driving the car
    def drive(self) -> None:
        print(f"The {self.brand} is driving")

    # Method to display car information with an additional number parameter
    def get_info(self, number: int) -> None:
        # number could represent quantity, position, or any extra info
        print(f"{number} {self.brand} with {self.horsepower} HP")