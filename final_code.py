class Person:
    def __init__(self,name):
        self.name = name

    def introduce(self):
        print(f"Hi, I'm {self.name}.")

class Customer(Person):
    def __init__(self,name,address):
        super().__init__(name)
        self.address = address

    def place_order(self,item):
        self.item = item
        return DeliveryOrder(self.name,self.item)

class Driver(Person):
    def __init__(self,name,vehicle):
        super().__init__(name)
        self.vehicle = vehicle

    def deliver(self,order):
        self.order = order
        print(f"{self.name} is delivering {order.item} to {order.customer} using {self.vehicle}.")


class DeliveryOrder():
    def __init__(self,customer,item,status="preparing"):
        self.customer = customer
        self.item = item
        self.status = status
 
    def assign_driver(self,driver):
        self.driver = driver
        return Driver(self.driver)

    def summary(self):
        print("Order Summary:")
        print(f"Item: {self.item}")
        print(f"Customer: {self.customer}")
        print(f"Status: {self.status}")
        print(f"Driver: {self.driver}")
        print()

Alice = Customer("Alice","01")
Bob = Customer("Bob","02")
David = Driver("David","motorcycle")
print()
Alice.introduce()
Bob.introduce()
David.introduce()

order_01 = Alice.place_order("Laptop")
order_01.assign_driver(David.name)
order_02 = Bob.place_order("Headphone")
order_02.assign_driver(David.name)
order_01.summary()
order_02.summary()
