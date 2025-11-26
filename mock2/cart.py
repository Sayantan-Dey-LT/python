cart = [{"product_name":"soap","quantity":5,"price":35},
        {"product_name":"shampoo","quantity":8,"price":150},
        {"product_name":"conditioner","quantity":5,"price":130},
        {"product_name":"serum","quantity":2,"price":80},
        {"product_name":"body-oil","quantity":2,"price":230}
        ]
##print(cart)

def add_to_cart(productName,quantity,price):
    cart.append({"product_name":productName,"quantity":quantity,"price":price})
    print("Product Added Successfully")
    return

def calculate_total():
    total = 0
    for item in cart:
        total += (item["quantity"]*item["price"])

    return total

def remove_item(productName):
    index = 0
    for item in cart:
        if item["product_name"] == productName:
            break
        index += 1
    cart.pop(index)
    print("Product removed successfully")

def showItems():
    print("Here are all the items in the cart:")
    for item in cart:
        print(item)
    print("The total cost is:",calculate_total())


while True:
    print("1 - View Cart\n2 - Add to cart\n3 - Remove from cart\n4 - See cart total\n5 - Exit")
    ch = int(input("Enter your choice:"))

    if ch == 1:
        showItems()
    elif ch == 2:
        productName = input("Enter Product name:")
        quantity = int(input("Enter Quantity:"))
        price = int(input("Enter price per piece:"))
        add_to_cart(productName,quantity,price)
    elif ch == 3:
        productName = input("Enter Product name:")
        remove_item(productName)
    elif ch == 4:
        print("The total cart price is:", calculate_total())
    elif ch == 5:
        print("Thank you for shopping with us... Visit again..!!")
        break
    else:
        print("Invalid input, Try again")
    print("_"*50)





        
