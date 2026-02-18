class Product:
    def __init__(self, price):
        self.price = price

    def __gt__(self, other):
        return self.price > other.price

p1 = Product(500)
p2 = Product(300)

print("Is p1 more expensive?", p1 > p2)
