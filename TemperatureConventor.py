print("Temperature Converter")
print("-" * 40)

while True:
    try:
        temp = float(input("Enter Temperature value: "))
        unit = input("Enter unit (C for Celsius, F for Fahrenheit, K for Kelvin): ").strip().upper()

        if unit == "C":
            F = (temp * 9/5) + 32
            K = temp + 273.15
            print(f"{temp}°C = {F:.2f}°F")
            print(f"{temp}°C = {K:.2f}K")

        elif unit == "F":
            C = (temp - 32) * 5/9
            K = C + 273.15
            print(f"{temp}°F = {C:.2f}°C")
            print(f"{temp}°F = {K:.2f}K")

        elif unit == "K":
            C = temp - 273.15
            F = (C * 9/5) + 32
            print(f"{temp}K = {C:.2f}°C")
            print(f"{temp}K = {F:.2f}°F")

        else:
            print("Invalid unit! Please enter C, F, or K.")

    except ValueError:
        print("Please enter a valid number for temperature.")

    choice = input("\nDo you want to convert another temperature? (y/n): ")
    if choice.lower() != "y":
        print("Goodbye!!")
        break
