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