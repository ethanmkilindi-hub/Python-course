print("=======GROCERY BILLING QUEUE==========")

low_price_items = 0
medium_price_items = 0
high_price_items = 0
customer_served = 0
total_sales = 0
billing = True

while billing:
    name = input("Enter the customer's name")
    item_count = int(input(f"Hello {name}! How many times are you buying" ))

    if  item_count <= 0:
        print("Invalid item count, please enter a postive number")
        continue
    customer_total = 0
    item_number = 1
    while item_number <= item_count:
        item_name = input("Enter the item name: ")
        item_quantity =int(input(f"Enter the quantity of {item_name} you need"))
        item_price = int(input(f"Enter the price of the {item_name}:"))
        item_total = item_price*item_quantity
        print(f"{item_name}: {item_quantity} * {item_price} = {item_total}")  
        customer_total += item_total
        if item_price <50:
            low_price_items += item_quantity
        elif item_price <= 100:
            medium_price_items += item_quantity
        else:
            high_price_items += item_quantity
            continue

        item_number += 1
        break
    customer_served += 1
    total_sales += customer_total
    print(f"\nTotal bill for {name}: {customer_total}")
    print("Billing Complete!")

    again = input("Next customer? (yes/no): ").strip().lower()
    if again != "yes":
        serving = False

print("\n=== Grocery Category Report ===")
for slot in range(1, 4):                      # outer for -- one denomination per loop
    if slot == 1: label, total = "Low price items", low_price_items 
    elif slot == 2: label, total = "Medium price total", medium_price_items
    else: label, total = "High price total", high_price_items
    if total > 0:
        print(f"   {label} : {total}", end="")

        for item in range(total):             
            print("*", end="")


        print()

