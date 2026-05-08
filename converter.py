def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")

    choice = input("Choose conversion: ")

    temp = float(input("Enter temperature: "))

    if choice == "1":
        result = (temp * 9/5) + 32
        print(f"Result: {result:.2f} °F")

    elif choice == "2":
        result = (temp - 32) * 5/9
        print(f"Result: {result:.2f} °C")

    elif choice == "3":
        result = temp + 273.15
        print(f"Result: {result:.2f} K")

    else:
        print("Invalid choice")


def pressure_converter():
    print("\nPressure Converter")
    print("1. atm to kPa")
    print("2. kPa to atm")
    print("3. mmHg to atm")

    choice = input("Choose conversion: ")

    value = float(input("Enter pressure value: "))

    if choice == "1":
        print(f"Result: {value * 101.325:.2f} kPa")

    elif choice == "2":
        print(f"Result: {value / 101.325:.4f} atm")

    elif choice == "3":
        print(f"Result: {value / 760:.4f} atm")

    else:
        print("Invalid choice")


def dilution_calculator():
    print("\nDilution Calculator (C1V1 = C2V2)")

    c1 = float(input("Enter starting concentration (C1): "))
    c2 = float(input("Enter final concentration (C2): "))
    v2 = float(input("Enter final volume (V2 in mL): "))

    v1 = (c2 * v2) / c1

    print(f"Volume of stock solution needed (V1): {v1:.2f} mL")


def ppm_converter():
    print("\nPPM Converter")
    print("1. ppm to mg/L")
    print("2. mg/L to ppm")

    choice = input("Choose conversion: ")

    value = float(input("Enter value: "))

    if choice == "1":
        print(f"Result: {value:.2f} mg/L")

    elif choice == "2":
        print(f"Result: {value:.2f} ppm")

    else:
        print("Invalid choice")


def molarity_converter():
    print("\nMolarity Calculator")
    grams = float(input("Enter mass (g): "))
    molar_mass = float(input("Enter molar mass (g/mol): "))
    volume = float(input("Enter solution volume (L): "))

    moles = grams / molar_mass
    molarity = moles / volume

    print(f"Molarity: {molarity:.4f} M")


def main():
    while True:
        print("\n=== Scientific Unit Conversion Toolkit ===")
        print("1. Temperature Converter")
        print("2. Pressure Converter")
        print("3. Dilution Calculator")
        print("4. PPM Converter")
        print("5. Molarity Calculator")
        print("6. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            temperature_converter()

        elif choice == "2":
            pressure_converter()

        elif choice == "3":
            dilution_calculator()

        elif choice == "4":
            ppm_converter()

        elif choice == "5":
            molarity_converter()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


main()