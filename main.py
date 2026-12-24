
print("==============================")
print("       WELCOME TO POWERWISE")
print("==============================")

print("Electricity Consumption Analysis")

while True:
    try:
        used_units = int(input("Enter electricity units: "))
        cost_per_unit = float(input("Enter cost per unit: "))

        if used_units <= 0 or cost_per_unit <= 0:
            print("Values must be greater than zero. Try again.")
            continue

        bill = used_units * cost_per_unit

        print("\n--------- BILL DETAILS ---------")
        print(f"Units consumed : {used_units}")
        print(f"Cost per unit  : ₹{cost_per_unit:.2f}")
        print(f"Total bill     : ₹{bill:.2f}")
        print("--------------------------------")

        print("Thank you for using POWERWISE!")
        break

    except ValueError:
        print("Invalid input! Please enter numbers only.")
