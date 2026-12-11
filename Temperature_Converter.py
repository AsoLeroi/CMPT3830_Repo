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