from abc import ABC, abstractmethod
class CartItem(ABC):
    @abstractmethod
    def accept(self, visitor):
        pass

class RegularItem(CartItem):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_price(self):
        return self.price

    def get_name(self):
        return self.name

    def accept(self, visitor):
        return visitor.visit_regular_item(self)

class SubscriptionItem(CartItem):
    def __init__(self, name, monthly_price, months):
        self.name = name
        self.monthly_price = monthly_price
        self.months = months

    def get_price(self):
        return self.monthly_price

    def get_months(self):
        return self.months

    def get_name(self):
        return self.name

    def accept(self, visitor):
        return visitor.visit_subscription_item(self)

class DigitalItem(CartItem):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def get_price(self):
        return self.price

    def get_name(self):
        return self.name

    def accept(self, visitor):
        return visitor.visit_digital_item(self)

