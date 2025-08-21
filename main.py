MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}
profit = 0

def is_resource_sufficient(order_ingredients):
    for item, amount in order_ingredients.items():
        if resources[item] < amount:
            print(f"Sorry, not enough {item}.")
            return False
    return True

def process_coins():
    print(f"Please insert coins.")
    quarter = int(input("How many quarters: "))
    dime = int(input("How many dimes: "))
    nickle = int(input("How many nickles: "))
    penny = int(input("How many pennies: "))
    total = (quarter * 0.25)+ (dime * 0.10) + (nickle * 0.05) + (penny * 0.01)
    return total

def is_transaction_successful(money_received,drink_cost):
    if money_received < drink_cost:
        print("Sorry, not enough money. Money refunded.")
        return False
    else:
        change = money_received - drink_cost
        if change > 0:
            print(f"Here is ${change} in change")
            global  profit
        profit += drink_cost
        return True

def make_coffee(drink_name, order_ingredients):
        for ingredient in order_ingredients:
            resources[ingredient] -= order_ingredients[ingredient]
        print(f"Here is your {drink_name}. Enjoy!")


is_on = True

while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

    if choice == "off":
        is_on = False
        exit()
    elif choice == "report":
        print(f"Water: {resources["water"]}ml")
        print(f"Milk: {resources["milk"]}ml")
        print(f"Coffee: {resources["coffee"]}g")
        print(f"Money: ${profit}")

    elif choice in MENU:
        drink = MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_transaction_successful(payment,drink["cost"]):
                make_coffee(choice,drink["ingredients"])
    else:
        print("Invalid option. Please choose a espresso, latte, or cappuccino.")








