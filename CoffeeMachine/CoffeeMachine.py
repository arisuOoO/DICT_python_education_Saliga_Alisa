class CoffeeMachine:
    def __init__(self):
        self.water = 400
        self.milk = 540
        self.coffee_beans = 120
        self.cups = 9
        self.money = 550

        self.state = "action"
        self.fill_step = 0
        self.temp_fill = {}

        self.recipes = {
            "1": {"name": "espresso", "water": 250, "milk": 0, "coffee": 16, "price": 4},
            "2": {"name": "latte", "water": 350, "milk": 75, "coffee": 20, "price": 7},
            "3": {"name": "cappuccino", "water": 200, "milk": 100, "coffee": 12, "price": 6},
        }

    def print_status(self):
        print("The coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.coffee_beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money")

    def can_make(self, recipe):
        if self.water < recipe["water"]:
            print("Sorry, not enough water!")
            return False
        if self.milk < recipe["milk"]:
            print("Sorry, not enough milk!")
            return False
        if self.coffee_beans < recipe["coffee"]:
            print("Sorry, not enough coffee beans!")
            return False
        if self.cups < 1:
            print("Sorry, not enough disposable cups!")
            return False
        return True

    def make_coffee(self, recipe):
        self.water -= recipe["water"]
        self.milk -= recipe["milk"]
        self.coffee_beans -= recipe["coffee"]
        self.cups -= 1
        self.money += recipe["price"]
        print("I have enough resources, making you a coffee!")

    def process_input(self, user_input):
        if self.state == "action":
            if user_input == "buy":
                self.state = "buy"
                print("What do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:")
            elif user_input == "fill":
                self.state = "fill"
                self.fill_step = 0
                self.temp_fill = {}
                print("Write how many ml of water do you want to add:")
            elif user_input == "take":
                print(f"I gave you {self.money}")
                self.money = 0
            elif user_input == "remaining":
                self.print_status()
            elif user_input == "exit":
                self.state = "exit"

        elif self.state == "buy":
            if user_input == "back":
                self.state = "action"
            elif user_input in self.recipes:
                recipe = self.recipes[user_input]
                if self.can_make(recipe):
                    self.make_coffee(recipe)
                self.state = "action"
            else:
                self.state = "action"

        elif self.state == "fill":
            try:
                amount = int(user_input)
            except ValueError:
                amount = 0
            if self.fill_step == 0:
                self.temp_fill["water"] = amount
                self.fill_step = 1
                print("Write how many ml of milk do you want to add:")
            elif self.fill_step == 1:
                self.temp_fill["milk"] = amount
                self.fill_step = 2
                print("Write how many grams of coffee beans do you want to add:")
            elif self.fill_step == 2:
                self.temp_fill["coffee"] = amount
                self.fill_step = 3
                print("Write how many disposable cups of coffee do you want to add:")
            elif self.fill_step == 3:
                self.temp_fill["cups"] = amount
                self.water += self.temp_fill.get("water", 0)
                self.milk += self.temp_fill.get("milk", 0)
                self.coffee_beans += self.temp_fill.get("coffee", 0)
                self.cups += self.temp_fill.get("cups", 0)
                self.state = "action"


if __name__ == "__main__":
    machine = CoffeeMachine()
    while machine.state != "exit":
        user_input = input("Write action (buy, fill, take, remaining, exit):\n> ")
        machine.process_input(user_input)
