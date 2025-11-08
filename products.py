class Product:
    """
    Represents a specific product available in the store. 
    It tracks the name, price, quantity, and active status of the item.
    """

    def __init__(self, name: str, price: float, quantity: int):
        """
        Initializes a new Product instance.

        Args:
            name (str): The name of the product (e.g., "MacBook Air M2").
            price (float): The price of a single unit.
            quantity (int): The initial stock quantity available.

        Raises:
            ValueError: If name is empty, or if price or quantity are negative.
        """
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
        """
        Returns the current stock quantity of the product.

        Returns:
            int: The current quantity.
        """
        return self.quantity

    def set_quantity(self, quantity):
        """
        Sets a new stock quantity for the product. Deactivates the product 
        if the new quantity is zero or less.

        Args:
            quantity (int): The new quantity to set.
        """
        if quantity <= 0:
            self.deactivate()
        else:
            self.quantity = quantity

    def is_active(self) -> bool:
        """
        Checks if the product is currently active and available for purchase.

        Returns:
            bool: True if active, False otherwise.
        """
        return self.active

    def deactivate(self):
        """
        Sets the product's status to inactive (self.active = False).
        """
        self.active = False

    def show(self):
        """
        Prints a string representation of the product's details.
        """
        print(f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}")

    def buy(self, quantity) -> float:
        """
        Attempts to purchase a given quantity of the product.
        Updates the stock quantity upon successful purchase.

        Args:
            quantity (int): The amount to purchase.

        Returns:
            float: The total cost of the purchase.

        Raises:
            ValueError: If the purchase quantity is not positive or exceeds available stock.
        """
        if quantity <= 0:
            raise ValueError("Purchase quantity must be positive.")
        elif quantity > self.quantity:
            raise ValueError("Quantity is not available.")
        else:
            self.quantity -= quantity
        return quantity * self.price
