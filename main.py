from products import Product  
from store import Store

# Setup initial stock of inventory
product_list = [
    Product("MacBook Air M2", price=1450, quantity=100),
    Product("Bose QuietComfort Earbuds", price=250, quantity=500),
    Product("Google Pixel 7", price=500, quantity=250)
]
best_buy = Store(product_list)


def start(store_obj):
    while True:
        print("\n   Store Menu")
        print("   ----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        user_input = input("Please choose a number: ")
        print()
  
        if user_input == "1":
            print("------")
            products = store_obj.get_all_products()
            if not products:
                print("Store currently has no active products.")
            else:
                for i, p in enumerate(products):
                    print(f"{i+1}. ", end="")
                    p.show()
            print("------")
        elif user_input == "2":
            total = store_obj.get_total_quantity()
            print(f"Total of {total} items in store.")
        elif user_input == "3":
            active_products = store_obj.get_all_products()

            if not active_products:
                print("\nCannot make an order. The store has no active products.")
                continue

            # Display active products for selection
            print("\n------ Active Products for Order ------")
            for i, p in enumerate(active_products):
                print(f"{i+1}. ", end="")
                p.show()
            print("---------------------------------------")

            shopping_list = []
            
            
            print("When you want to finish order, enter empty text.")

            while True:
                product_num_input = input("Which product # do you want? ")

                if product_num_input == '':
                    break

                # Input Collection and Validation
                try:
                    product_index = int(product_num_input) - 1

                    if product_index < 0 or product_index >= len(active_products):
                        raise IndexError("Invalid product number selected.")

                    quantity_input = input("Enter quantity: ")
                    quantity = int(quantity_input)

                    if quantity <= 0:
                        raise ValueError("Quantity must be a positive number.")

                    selected_product = active_products[product_index]
                    shopping_list.append((selected_product, quantity))
                    print(
                        f"Added {quantity} of {selected_product.name} to order.")

                except ValueError:
                    print(
                        "ERROR: Please enter valid integer numbers for both product and quantity.")
                except IndexError as e:
                    print(f"ERROR: {e}")
                except Exception:
                    print("An unknown error occurred with your input. Try again.")

            if shopping_list:
                print("\n--- Processing Order ---")
                total_cost = store_obj.order(shopping_list)
                print(f"\nOrder cost: {total_cost} dollars.")
            else:
                print("\nOrder cancelled. No items were added to the shopping list.")

        elif user_input == "4":
            print("Goodbye! Thank you for using Store System.")
            break
        else:
            print(
                f"Invalid choice: {user_input}. Please enter number between (1-4).")


if __name__ == "__main__":
    start(best_buy)
