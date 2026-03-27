inventory = []

def add_product():
    product_name = str(input("enter the product name: "))
    product_price = float(input("enter the product price: "))
    product_quantity = int(input("enter the product quantity: "))

    product = {
        "p_name" : product_name,
        "p_price" : product_price,
        "p_quantity" : product_quantity
    }

    inventory.append(product)

def show_inventary():
    if not inventory:
        print(" ")
        print ("INVENTORY IS EMPTY")
        print(" ")
    else:
        print(" ")
        print("PRODUCT LIST")
        print(" ")
        for p in inventory:
            print(f"p_name: {p["p_name"]} | p_price: {p["p_price"]} | p_quantity: {p["p_quantity"]}")
    print("")      

def calculate_stadistics():
    if not inventory:
        print(" ")
        print("NO DATA TO CALCULATE")
        print(" ")
        return

    final_total = 0
    unit_value = 0

    for p in inventory:
        final_total += p["p_price"] * p["p_quantity"]
        unit_value += p["p_quantity"]

    print(" INVENTORY STADISTICS ")
    print(" ")
    print(f"total inventory value: ${final_total}")
    print(f"Total quantity of products registered: {unit_value}")
    print(" ")


def menu():
    cont = True
    while cont:
        print ("----- WELCOME TO INVENTORY -----")
        print (" ")
        print ("choose the option that you want to do")
        print (" ")
        print ("1. add a new product")
        print ("2. show inventory")
        print ("3. stadistics calculate")
        print ("4. exit")

        choose = (input("choose an option: "))

        if choose == "1":
            add_product()
        elif choose == "2":
            show_inventary()
        elif choose == "3":
            calculate_stadistics()
        elif choose == "4":
            print("Thank you for using the program")
            cont = False
        else:
            print("Invalid option. Please try again.")

menu()