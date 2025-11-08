from products import Product


class Store:
    """
    Manages a collection of Product objects and facilitates bulk orders.
    """
    def __init__(self, products_list: list[Product]):
        """
        Initializes the Store with an initial list of products.

        Args:
            products_list (list[Product]): A list of initial Product objects.
        """
        self.products_list = products_list

    def add_product(self, product):
        """
        Adds a new Product object to the store's inventory.

        Args:
            product (Product): The Product instance to add.
        """
        self.products_list.append(product)

    def remove_product(self, product):
        """
        Removes a specific Product object from the store's inventory.

        Args:
            product (Product): The Product instance to remove.
        """
        self.products_list.remove(product)

    def get_total_quantity(self) -> int:
        """
        Calculates the total stock quantity across all products in the store.

        Returns:
            int: The sum of quantities of all products.
        """
        total_quantity = 0
        for p in self.products_list:
            total_quantity += p.get_quantity()
        return total_quantity

    def get_all_products(self) -> list[Product]:
        """
        Returns a list containing only the Product objects that are currently active.

        Returns:
            list[Product]: A list of active Product instances.
        """
        active_products = []
        for p in self.products_list:
            if p.is_active():
                active_products.append(p)
        return active_products
                

    def order(self, shopping_list) -> float:
        """
        Processes a bulk order from a list of products and quantities.
        Handles failed purchases (e.g., out of stock) by catching the exception 
        and continuing the order process without crashing.

        Args:
            shopping_list (list[tuple[Product, int]]): A list of (Product, quantity) tuples.

        Returns:
            float: The total cost of all successful purchases in the order.
        """
        total_price = 0.0
        for product, quantity in shopping_list:
            try:
                cost = product.buy(quantity)
                total_price += cost
            except ValueError as e:
                print(f"Out of Stock. {e}")
        return total_price
        
      