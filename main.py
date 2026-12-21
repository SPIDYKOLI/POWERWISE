print("================================")
print("       WELCOME TO POWERWISE")
print("================================")

print("Smart Energy Monitoring System")
print("Monitor. Analyze. Save Energy.")
while True:
    try:
        used_units= int(input('Enter units used ?'))
        cost_per_unit=int(input('Enter cost/unit ?'))
        if cost_per_unit < 0 or used_units < 0:
            print('values cannot be negative ')
            continue
        bill = used_units*cost_per_unit
        print(f'units used : {used_units}')
        print(f'cost/unit  : {cost_per_unit}')
        print('--------------------------------------')
        print(f'yous estimated bill is ₹{bill:.2f}')
        print('======================================')
        print('Thanks for using POWERWISE')
        break

    except ValueError:
        print("Invalid input! Please enter numbers only.")