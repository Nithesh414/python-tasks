
# Product name and price
products = {
    "pen": 20,
    "bag": 600,
    "book": 250,
    "laptop": 50000,
    "mouse": 500
}

cart = []

while True:
    print("\n--- ONLINE SHOPPING CART ---")
    print("1. Display Products")
    print("2. Add Product")
    print("3. Display Unique Products")
    print("4. Display Quantity")
    print("5. Remove Product")
    print("6. Calculate Bill")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Available Products:")

        for name, price in products.items():
            print(name, ":", price)

    elif choice == 2:
        name = input("Enter product name: ")
        name = name.strip().lower()

        if name in products:
            cart.append(name)
            print("Product added to cart!")
        else:
            print("Product not available!")

    elif choice == 3:
        unique = set(cart)
        print("Unique Products:", sorted(unique))

    elif choice == 4:
        quantity = {}

        for item in cart:
            if item in quantity:
                quantity[item] += 1
            else:
                quantity[item] = 1

        print("Quantity:", quantity)

    elif choice == 5:
        name = input("Enter product to remove: ")
        name = name.strip().lower()

        if name in cart:
            cart.remove(name)
            print("Product removed!")
        else:
            print("Product not found in cart!")

    elif choice == 6:
        total = 0

        for item in cart:
            total += products[item]

        print("Total: ₹", total)

        if total > 1000:
            discount = total * 0.10
            amount = total - discount

            print("Discount: ₹", discount)
            print("Amount after discount: ₹", amount)

        else:
            print("No discount applied!")
            print("Final Amount: ₹", total)

    elif choice == 7:
        print("Thank you for shopping!")
        break

    else:
        print("Invalid choice!")
