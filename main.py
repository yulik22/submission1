from Invoice import Invoice
from Security import Stock, Bond, Option
from Animals import Dog, Cat, Animal  
from Controller import Controller 

# --- שאלה 1
print("\n--- Question 1: ---")
my_invoice = Invoice(101, "Yuli Katan", "2026-01-07", ["Laptop", "Mouse"], 4500)

my_invoice.print_invoice_details()

my_invoice.amount = 5000 
print(f"Updated amount: {my_invoice.amount}")

my_invoice.amount = -100 

my_invoice.mark_as_paid()

# --- שאלה 2
print("\n--- Question 2: ---")

apple_stock = Stock("Apple Inc.", "AAPL", 150.0, "Technology")
print(apple_stock.get_info())  
print(f"Dividend (2%): ${apple_stock.calculate_dividend(2)}") 

us_bond = Bond("US Treasury", "US10Y", 1000.0, 0.03)
print(us_bond.get_info())
print(f"Yield in 5 years: ${us_bond.project_yield(5):.2f}")

call_option = Option("Call Apple", "AAPL-OPT", 5.5, "2026-01-01")
print(call_option.get_info())
print(f"Is Expired (vs 2026-05-01)? {call_option.is_expired('2026-05-01')}")

# --- שאלה 3
print("\n--- Question 3: ---")

animals = [Dog(), Cat()]

for animal in animals:
    if isinstance(animal, Animal):
        print(animal.speak())

# --- שאלה 4: לולאת 
def check_if_multiple(a, b):
    if a == 0 or b == 0:
        return False
    if a % b == 0 or b % a == 0:
        return True
    return False

print("\n--- Question 4: ---")
print("Enter numbers to check multiples. Enter -1 to stop.")

while True:
    try:
        num1 = int(input("Enter first number: "))
        
        if num1 == -1:
            print("Goodbye!")
            break 
            
        num2 = int(input("Enter second number: "))
        if num2 == -1:
            print("Goodbye!")
            break

        result = check_if_multiple(num1, num2)

        if result:
            print(f"YES! {num1} and {num2} are multiples.")
        else:
            print(f"No. {num1} and {num2} are NOT multiples.")
            
    except ValueError:
        print("Please enter valid numbers only!")


# --- שאלה 5:

if __name__ == "__main__":
    print("\n--- Question 5: ---")
    c = Controller()
    c.run()
