# Temperature Converter
# Converts a temperature from Celsius to Fahrenheit.


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def main():
    print("Temperature Converter")
    c = float(input("Enter temperature in Celsius: "))
    print("Fahrenheit:", celsius_to_fahrenheit(c))


if __name__ == "__main__":
    main()

# Temperature Converter
# Converts temperatures between Celsius and Fahrenheit.


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def main():
    print("=== Temperature Converter ===")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    choice = input("Choose an option: ")

    if choice == "1":
        c = float(input("Enter temperature in Celsius: "))
        print("Fahrenheit:", celsius_to_fahrenheit(c))
    elif choice == "2":
        f = float(input("Enter temperature in Fahrenheit: "))
        print("Celsius:", fahrenheit_to_celsius(f))


if __name__ == "__main__":
    main()

# Temperature Converter
# Converts temperatures between Celsius, Fahrenheit and Kelvin.


def celsius_to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


def celsius_to_kelvin(celsius):
    return celsius + 273.15


def get_number(prompt):
    """Keep asking until the user types a valid number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That is not a number. Please try again.")


def main():
    print("=== Temperature Converter ===")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    choice = input("Choose an option: ")

    if choice == "1":
        c = get_number("Enter temperature in Celsius: ")
        print(f"{c:.2f} C = {celsius_to_fahrenheit(c):.2f} F")
    elif choice == "2":
        f = get_number("Enter temperature in Fahrenheit: ")
        print(f"{f:.2f} F = {fahrenheit_to_celsius(f):.2f} C")
    elif choice == "3":
        c = get_number("Enter temperature in Celsius: ")
        print(f"{c:.2f} C = {celsius_to_kelvin(c):.2f} K")
    else:
        print("Invalid choice. Please run the program again.")


if __name__ == "__main__":
    main()