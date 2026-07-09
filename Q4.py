class Mobile:

    discount_percentage = 10

    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def display_mobile(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)

    def calculate_discount_price(self):
        discount = self.price * Mobile.discount_percentage / 100
        final_price = self.price - discount
        print("Price After Discount:", final_price)
        print()

    @classmethod
    def change_discount(cls, new_discount):
        cls.discount_percentage = new_discount


m1 = Mobile("Samsung", "A35", 30000)
m2 = Mobile("Vivo", "V50", 25000)
m3 = Mobile("Realme", "Narzo", 18000)

m1.display_mobile()
m1.calculate_discount_price()

Mobile.change_discount(20)

m2.display_mobile()
m2.calculate_discount_price()

m3.display_mobile()
m3.calculate_discount_price()