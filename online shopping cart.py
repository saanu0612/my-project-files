#online shopping cart
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product, qty):
        self.items.append((product, qty))

    def show_bill(self):
        total = 0
        print("\nShopping Cart")

        for product, qty in self.items:
            amount = product.price * qty
            total += amount
            print(product.name, "x", qty, "=", amount)

        if total > 1000:
            discount = total * 0.10
            total -= discount
            print("Discount:", discount)

        print("Final Amount:", total)


cart = Cart()

n = int(input("Enter number of products: "))

for i in range(n):
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    qty = int(input("Enter quantity: "))

    p = Product(name, price)
    cart.add_item(p, qty)

cart.show_bill()