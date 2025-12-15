from products import Product
from store import Store

def start(store: Store):
    while True:
        print("\nStore Menu:")
        print("-----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            products = store.get_all_products()
            if not products:
                print("No active products in store.")
            else:
                for idx, product in enumerate(products, start=1):
                    print(f"{idx}. {product.name}, Price: {product.price}, Quantity: {product.get_quantity()}")

        elif choice == "2":
            print(f"Total quantity in store: {store.get_total_quantity()}")

        elif choice == "3":
            products = store.get_all_products()
            if not products:
                print("No products available to order.")
                continue

            order_list = []
            print("Enter product numbers and quantities (empty input to finish):")
            for idx, product in enumerate(products, start=1):
                print(f"{idx}. {product.name} (Available: {product.get_quantity()})")

            while True:
                prod_choice = input("Select product number (or press Enter to finish): ").strip()
                if prod_choice == "":
                    break
                try:
                    prod_index = int(prod_choice) - 1
                    if prod_index < 0 or prod_index >= len(products):
                        print("Invalid product number.")
                        continue
                    quantity = int(input(f"Enter quantity for {products[prod_index].name}: ").strip())
                    order_list.append((products[prod_index], quantity))
                except ValueError:
                    print("Invalid input. Please enter numbers only.")

            if order_list:
                try:
                    total_price = store.order(order_list)
                    print(f"Order successful! Total cost: {total_price} dollars.")
                except Exception as e:
                    print(f"Order failed: {e}")

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please enter 1-4.")


def main():
    # setup initial stock of inventory
    product_list = [
        Product("MacBook Air M2", price=1450, quantity=100),
        Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        Product("Google Pixel 7", price=500, quantity=250),
    ]
    best_buy = Store(product_list)

    # start the user interface
    start(best_buy)


if __name__ == "__main__":
    main()
