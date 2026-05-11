"""
Name: Chiano Arcari
Date: May 10, 2026
Program: Mini Shopping Checkout
"""
shoppingList = []          # global list
taxRate = 0.13             # global variable
itemsInCart = 1

def addItems():            # procedure
    global itemsInCart
    # ask for 5 items and add them to shoppingList
    while True:
        itemName = input(f"Enter item {itemsInCart}: ").strip()
        if not itemName:
            print("Please enter a valid name")
        else:
            break
    while True:
        try:
            shoppingList.append([itemName,float(input(f"Enter the price of {itemName}: "))])
            itemsInCart += 1
            break
        except ValueError:
            print("Enter a valid price")

def calculateTax(subtotal): # function
    # return subtotal * taxRate
    subtotal = sum([item[1] for item in subtotal])
    return [subtotal, subtotal*taxRate, subtotal*(taxRate+1)]

def viewCart():
    for i in range(len(shoppingList)):
        print(f"{i+1}. {shoppingList[i][0]}, ${shoppingList[i][1]:.2f}")

def printReceipt(subtotal, tax, total): # procedure
    # print subtotal, tax, and total using f-strings
    print(f"Subtotal: ${round(subtotal,2)}\nTax: ${round(tax,2)}\nTotal: ${round(total,2)}")

def removeItem():
    global itemsInCart
    while True:
        try:
            item = int(input("Enter item number to remove: "))-1
            if 0 <= item < len(shoppingList):
                del shoppingList[item]
                itemsInCart -= 1
                break
            else:
                print("Invalid item number")
        except ValueError:
            print("Enter a valid number")

def checkValid(function):
    if shoppingList:
        function()
    else:
        print("No items in cart")

# Main program code goes here
while True:
    print()
    match input("1. Add Items | 2. View Cart | 3. Remove Item | 4. Checkout | 5. Exit: "):
        case "1":
            print()
            addItems()
        case "2":
            print()
            checkValid(viewCart)
        case "3":
            print()
            checkValid(removeItem)
        case "4":
            print()
            printReceipt(*calculateTax(shoppingList))
        case "5":
            break
        case _:
            print("Invalid input")