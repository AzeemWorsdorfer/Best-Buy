class Product:
    """Represents a product with a name, price, quantity, and active status."""
    def __init__(self, name: str, price: float, quantity: int):
        if not isinstance(name, str):
            raise TypeError("Name must be a string.")
        if not name.strip():
            raise ValueError("Name cant be empty or just spaces.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cant be negative.")
        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self) -> int:
        return self.quantity

    def set_quantity(self, quantity):
        if quantity <= 0:
            self.deactivate()
        else:
            self.quantity = quantity

    def is_active(self) -> bool:
        return self.active

    def deactivate(self):
        self.active = False

    def show(self):
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity) -> float:
        if quantity <= 0:
            raise ValueError("Purchase quantity must be positive.")
        elif quantity > self.quantity:
            raise ValueError("Quantity is not available.")
        else:
            self.quantity -= quantity
        return quantity * self.price

bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
mac = Product("MacBook Air M2", price=1450, quantity=100)

