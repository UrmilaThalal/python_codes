class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def show_details(self):
        print("Laptop Brand:", self.brand)
        print("Price:", self.price)


# Creating objects (new laptops)
laptop1 = Laptop("Dell", 80000)
laptop2 = Laptop("HP", 75000)

# Calling method
laptop1.show_details()
laptop2.show_details()