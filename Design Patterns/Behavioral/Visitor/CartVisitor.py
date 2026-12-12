from abc import ABC, abstractmethod
class CartVisitor(ABC):
    @abstractmethod
    def visit_regular_item(self, item):
        pass

    @abstractmethod
    def visit_subscription_item(self, item):
        pass

    @abstractmethod
    def visit_digital_item(self, item):
        pass

class DiscountVisitor(CartVisitor):
    def visit_regular_item(self, item):
        discounted_price = item.get_price() * 0.8
        print(f'Discount applied on regular item: {item.get_name()}')
        return discounted_price

    def visit_subscription_item(self, item):
        total_price = item.get_price() * item.get_months()
        discount = 0.3 if item.get_months() >= 6 else 0
        discounted_price = total_price * (1 - discount)
        print(f'Discount applied on subscription item: {item.get_name()}')
        return discounted_price

    def visit_digital_item(self, item):
        discounted_price = item.get_price() * 0.9
        print(f'Discount applied on digital item: {item.get_name()}')
        return discounted_price

