# smartphone.py

class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand
        self.model = model
        self.battery_life = battery_life  # in hours

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}...")

    def charge(self, hours):
        self.battery_life += hours
        print(f"Charged for {hours}h. Battery life now: {self.battery_life}h")

    def __str__(self):
        return f"{self.brand} {self.model} with {self.battery_life}h battery life"


# Inheritance: GamingSmartphone extends Smartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, battery_life, gpu_power):
        super().__init__(brand, model, battery_life)
        self.gpu_power = gpu_power

    def play_game(self, game):
        print(f"Playing {game} with GPU power {self.gpu_power} on {self.brand} {self.model}!")

    # Polymorphism: overriding __str__
    def __str__(self):
        return f"{self.brand} {self.model} (Gaming Edition) with {self.battery_life}h battery life and GPU {self.gpu_power}"


if __name__ == "__main__":
    phone1 = Smartphone("Samsung", "S24", 20)
    print(phone1)
    phone1.call("08123456789")
    phone1.charge(5)

    gamer_phone = GamingSmartphone("Asus", "ROG Phone 7", 15, "Adreno 740")
    print(gamer_phone)
    gamer_phone.play_game("Call of Duty Mobile")
