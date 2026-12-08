annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))
portion_down_payment = 0.20     # banks lend 80%; you pay 20% up front
annual_return = 0.07            # savings earn 7% a year

down_payment = int(portion_down_payment*total_cost)
monthly_saving = (annual_salary / 12) * portion_saved
monthly_return = annual_return / 12

month = 0
saving = 0.0

while saving < down_payment:
    saving = saving * (1 + monthly_return) + monthly_saving
    month += 1
    
year = round(month/12,1)
print(f"Down payment: ₹{down_payment:,}")
print(f"Number of months: {month} (about {year} years)")
