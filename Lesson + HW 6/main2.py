cart = []
user = 0

while user != "done":
    user = input("Enter an item to add to your cart (or type 'done' to finish): ")
    if user == "done":
       break
    elif user == "remove":
        item = input("Enter an item to remove from your cart: ")
        if item in cart:
            cart.remove(item)
        else:
            print(f"{item} not found in cart.")
    else:
        cart.append(user)

if cart == []:
    print("Your cart is empty!")
else:
    for items in cart:
        print(items.upper())