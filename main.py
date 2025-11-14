from products import Product
from store import Store

# --- Setup Function ---


def create_store():
    """Initializes the list of products and creates the Store object."""
    product_list = [
        Product("MacBook Air M2", price=1450, quantity=100),
        Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        Product("Google Pixel 7", price=500, quantity=250)
    ]
    return Store(product_list)

# --- Helper Functions for Store Operations ---


def display_products(store_obj):
    """Handles the logic for menu choice 1: Listing all products."""
    print("------")
    products = store_obj.get_all_products()
    if not products:
        print("Store currently has no active products.")
    else:
        for i, p in enumerate(products):
            print(f"{i+1}. ", end="")
            p.show()
    print("------")


def show_total_inventory(store_obj):
    """Handles the logic for menu choice 2: Showing total inventory quantity."""
    total = store_obj.get_total_quantity()
    print(f"Total of {total} items in store.")

# --- Input Validation Function ---


def get_validated_order_item(active_products):
    """
    Prompts the user for a product number and quantity,
    validates the input, and returns the (Product, quantity) tuple.
    Returns None if input is empty or validation fails.
    """
    try:
        product_num_input = input("Which product # do you want? ")

        if product_num_input == '':
            return None

        # 1. Validate Product Number
        product_index = int(product_num_input) - 1

        if not (0 <= product_index < len(active_products)):
            raise IndexError("Invalid product number selected.")

        selected_product = active_products[product_index]

        # 2. Validate Quantity
        quantity_input = input("Enter quantity: ")
        quantity = int(quantity_input)

        if quantity <= 0:
            raise ValueError("Quantity must be a positive number.")

        # Return the valid item tuple
        return (selected_product, quantity)

    except ValueError:
        print("ERROR: Please enter valid integer numbers for both product and quantity.")
        return False
    except IndexError as e:
        print(f"ERROR: {e}")
        return False
    except Exception:
        print("An unknown error occurred with your input. Try again.")
        return False


def process_order(store_obj):
    """Handles the logic for menu choice 3: Making an order."""
    active_products = store_obj.get_all_products()

    if not active_products:
        print("\nCannot make an order. The store has no active products.")
        return

    # Display active products for selection
    print("\n------ Active Products for Order ------")
    for i, p in enumerate(active_products):
        print(f"{i+1}. ", end="")
        p.show()
    print("---------------------------------------")

    shopping_list = []
    print("When you want to finish order, enter empty text.")

    while True:
        # Call the dedicated validation function
        result = get_validated_order_item(active_products)

        if result is None:
            # User entered empty text, finish the order loop
            break
        elif result is not False:
            # Input was valid, result is (Product, quantity) tuple
            selected_product, quantity = result
            shopping_list.append(result)
            print(f"Added {quantity} of {selected_product.name} to order.")

        # If result is False, validation failed, the loop continues and prompts again

    if shopping_list:
        print("\n--- Processing Order ---")
        total_cost = store_obj.order(shopping_list)
        print(f"\nOrder cost: ${total_cost} ")
    else:
        print("\nOrder cancelled. No items were added to the shopping list.")

# --- Main Menu Function ---


def display_menu():
    """Displays the main menu options and returns the user's choice."""
    print("\n   Store Menu")
    print("   ----------")
    print("1. List all products in store")
    print("2. Show total amount in store")
    print("3. Make an order")
    print("4. Quit")
    user_input = input("Please choose a number: ")
    print()
    return user_input


def start(store_obj):
    """Main loop for the store system."""
    while True:
        user_choice = display_menu()

        if user_choice == "1":
            display_products(store_obj)
        elif user_choice == "2":
            show_total_inventory(store_obj)
        elif user_choice == "3":
            process_order(store_obj)
        elif user_choice == "4":
            print("Goodbye! Thank you for using Store System. 👋")
            break
        else:
            print(
                f"Invalid choice: {user_choice}. Please enter number between (1-4).")


if __name__ == "__main__":
    best_buy = create_store()
    start(best_buy)
