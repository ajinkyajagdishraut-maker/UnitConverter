def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles / 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(lbs):
    return lbs / 2.20462

def get_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a valid number.")

def main():
    while True:
        print("\n=== Command-Line Unit Converter ===")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")
        print("3. Kilometers to Miles")
        print("4. Miles to Kilometers")
        print("5. Kilograms to Pounds")
        print("6. Pounds to Kilograms")
        print("7. Exit")

        choice = input("Choose an option (1-7): ").strip()

        if choice == "7":
            print("Goodbye!")
            break

        conversions = {
            "1": ("Celsius", "Fahrenheit", celsius_to_fahrenheit),
            "2": ("Fahrenheit", "Celsius", fahrenheit_to_celsius),
            "3": ("Kilometers", "Miles", km_to_miles),
            "4": ("Miles", "Kilometers", miles_to_km),
            "5": ("Kilograms", "Pounds", kg_to_pounds),
            "6": ("Pounds", "Kilograms", pounds_to_kg),
        }

        if choice in conversions:
            from_unit, to_unit, func = conversions[choice]
            value = get_number(f"Enter value in {from_unit}: ")
            result = func(value)
            print(f"{value:.2f} {from_unit} = {result:.2f} {to_unit}")
        else:
            print("Invalid choice. Please select a number from 1 to 7.")

if __name__ == "__main__":
    main()