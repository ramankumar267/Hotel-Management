#Define the menu of restaurant
menu ={
    'pizza':40,
    'pasta':50,
    'Burger':60,
    'salad':70,
    'coffee':80,
}

#Great
print("welcome to Sita Ram Reataurant")
print("Pizza: Rs40\nPasta: Rs50\nBurger: Rs60\nsalad: Rs70\ncoffee: Rs80 ")

order_total = 0
#80 + 70 = 150

item_1 = input("Enter the name of item you want to order = ")
if item_1 in menu:
    order_total += menu[item_1] # 0 + 50
    print("Your item {item_1} has been added to your order")

else:
   print(f"Ordered item {item_1} is not available yet!")

another_order = input("Do you want to add another item (Yes/No) ")
if another_order == "Yes":
    item_2 = input("Enter the name of second item = ")
    if item_2 in menu:
       order_total += menu[item_2]
       print("item {item_2} has been added to order")
    else:
       print(f"Ordered item {item_2} is not available!")

print(f"The total amount of items to pay is {order_total}")            
