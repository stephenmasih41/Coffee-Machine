# ☕ Python Coffee Machine

Welcome to my **Coffee Machine project**!\
This is my **15th day of the Python Bootcamp** 🎉 and today I built a
program that simulates a coffee vending machine.

It can brew **Espresso, Latte, and Cappuccino** while handling
resources, coins, and transactions just like a real machine 🏪.

------------------------------------------------------------------------

## ✨ Features

-   ✅ Choose between **Espresso, Latte, Cappuccino**.
-   ✅ Insert coins 💰 (quarters, dimes, nickels, pennies).
-   ✅ Calculates **total money** and **gives change**.
-   ✅ Checks if there are enough **ingredients** to make the drink.
-   ✅ Shows **machine report** (water, milk, coffee, money).
-   ✅ Option to **turn off** the machine 🔌.

------------------------------------------------------------------------

## 📂 Code Breakdown

### 📝 Menu & Resources

``` python
MENU = {...}       # Coffee menu with recipes & prices  
resources = {...}  # Water, milk, coffee storage  
profit = 0         # Tracks total money earned
```

-   `MENU`: Dictionary storing drinks with their **ingredients and
    cost**.
-   `resources`: Keeps track of machine's available **water, milk, and
    coffee**.
-   `profit`: Increases whenever a successful purchase is made.

------------------------------------------------------------------------

### 🔍 Check Resources

``` python
def is_resource_sufficient(order_ingredients): ...
```

-   Ensures the machine has enough **ingredients** before making a
    drink.
-   Prints a warning if an item runs out (e.g., "Sorry, not enough
    water.").

------------------------------------------------------------------------

### 💰 Process Coins

``` python
def process_coins(): ...
```

-   Asks user to insert coins: **quarters, dimes, nickels, pennies**.
-   Converts the total to dollars and returns it.

------------------------------------------------------------------------

### ✅ Transaction Handling

``` python
def is_transaction_successful(money_received, drink_cost): ...
```

-   Checks if inserted money is **enough to buy** the selected drink.
-   If not → refunds money.
-   If enough → adds profit and returns change (if any).

------------------------------------------------------------------------

### ☕ Make Coffee

``` python
def make_coffee(drink_name, order_ingredients): ...
```

-   Deducts used ingredients from resources.
-   Serves the drink with a friendly message: *"Here is your latte.
    Enjoy!"* 😋

------------------------------------------------------------------------

### 🔄 Main Loop

``` python
while is_on: ...
```

-   Runs the machine until turned off.
-   Options:
    -   `"espresso" / "latte" / "cappuccino"` → order a drink.
    -   `"report"` → show current resources and profit 📊.
    -   `"off"` → shut down the machine.

------------------------------------------------------------------------


## 📊 Example Usage

    What would you like? (espresso/latte/cappuccino): latte  
    Please insert coins.  
    How many quarters: 12  
    How many dimes: 0  
    How many nickles: 0  
    How many pennies: 0  
    Here is $0.5 in change  
    Here is your latte. Enjoy! ☕

------------------------------------------------------------------------

## 🏆 Bootcamp Progress

-   📅 **Day 15** of Python Bootcamp.
-   🧑‍💻 Practiced: **functions, loops, dictionaries, conditionals, user
    input, and simulation logic**.
-   🚀 Getting closer to mastering Python step by step!.
