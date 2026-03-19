class FoodOrder:
    def __init__(self,customer_name,item,price):
        self.customer_name=customer_name
        self.item =item
        self.price=price
        def show_order(self):
            print("customer_name: {}".format(self.customer_name))
            print("item: {}".format(self.item))
            order1 = FoodOrder(customer_name:"urmila",item:"burger",price:150)
            order2 = FoodOrder(customer_name:"urmila",item:"burger",price:100)
            print(order1.customer_name,order1.iitem,order1.price)
            print(order1.customer_name,order2.price)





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