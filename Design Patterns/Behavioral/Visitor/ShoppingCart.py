from CartItem import RegularItem, SubscriptionItem, DigitalItem
from CartVisitor import DiscountVisitor
class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def calculate_price(self, visitor):
        total_price = 0
        for item in self.items:
            total_price += item.accept(visitor)
        return total_price

if __name__ == '__main__':
    cart = ShoppingCart()

    cart.add_item(RegularItem('Macbook', 1500))
    cart.add_item(SubscriptionItem('Netflix', 15, 6))
    cart.add_item(DigitalItem('E-Book', 30))

    discount_visitor = DiscountVisitor()
    total = cart.calculate_price(discount_visitor)

    print(f'Total cart price after discount = {total}')
