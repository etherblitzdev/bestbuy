from products import Product

def main():
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    mac = Product("MacBook Air M2", price=1450, quantity=100)

    print(bose.buy(50))       # 50 * 250 = 12500
    print(mac.buy(100))       # 100 * 1450 = 145000
    print(mac.is_active())    # False, because quantity reached 0

    bose.show()               # Bose QuietComfort Earbuds, Price: 250, Quantity: 450
    mac.show()                # MacBook Air M2, Price: 1450, Quantity: 0

    bose.set_quantity(1000)   # Reset quantity
    bose.show()               # Bose QuietComfort Earbuds, Price: 250, Quantity: 1000

if __name__ == "__main__":
    main()
