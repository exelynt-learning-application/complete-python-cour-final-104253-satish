# Basic Python Programming Concepts

def calculate_total(price, quantity):
    """Calculate the total cost."""
    return price * quantity


# Variables and different data types
name = input("Enter your name: ")
age_input = input("Enter your age: ")

# Basic error handling
try:
    age = int(age_input)
except ValueError:
    print("Invalid age. Please enter a whole number.")
    age = 0

# User input
item = input("Enter the item you want to buy: ")

try:
    price = float(input("Enter the price of the item: "))
    quantity = int(input("Enter the quantity: "))
except ValueError:
    print("Invalid price or quantity.")
    price = 0
    quantity = 0

# Function call and calculation
total = calculate_total(price, quantity)

# Operators
discount = 0.10
discount_amount = total * discount
final_amount = total - discount_amount

# Conditional statement
if age >= 18:
    customer_type = "Adult"
else:
    customer_type = "Minor"

print("\n--- Customer Details ---")
print("Name:", name)
print("Age:", age)
print("Customer Type:", customer_type)
print("Item:", item)
print("Price:", price)
print("Quantity:", quantity)

# Loop
print("\nCounting purchased items:")
for i in range(1, quantity + 1):
    print("Item", i)

# Display calculations
print("\n--- Bill Summary ---")
print("Original Total: ₹", total)
print("Discount: ₹", discount_amount)
print("Final Amount: ₹", final_amount)

# Final conditional statement
if final_amount > 1000:
    print("You received a 10% discount!")
else:
    print("Thank you for your purchase!")
