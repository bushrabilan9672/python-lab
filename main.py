from utils import square, is_even, celsius_to_fahrenheit, greet

# Get user input
try:
    number = float(input("Enter a number: "))
    
    # Calculate and display results
    print(f"Square: {square(number)}")
    print(f"Is even? {is_even(number)}")
    print(f"Celsius to Fahrenheit: {celsius_to_fahrenheit(number)}")
    
    # Display greeting
    name = input("What's your name? ")
    print(greet(name))
    
except ValueError:
    print("Please enter a valid number.")
