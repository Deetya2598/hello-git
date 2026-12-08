annual_salary = float(input("Annual salary (₹): "))
portion_saved = float(input("Portion saved (e.g. 0.30): "))
total_cost = float(input("Flat cost (₹): "))
semi_annual_raise = float(input("raise every 6 months: "))
annual_return =0.07

down_payment = int(0.2 * total_cost)

saving= 0
month =0

while saving < down_payment:
    monthly_saving = (annual_salary / 12) * portion_saved
    monthly_return = annual_return / 12
    saving = saving * (1 + monthly_return) + monthly_saving
    month += 1
    if month %6 ==0:
        annual_salary *= 1 + semi_annual_raise
        
year = round(month/12,1)
print(f"Down payment: ₹{down_payment:,.0f}")
print(f"Number of months: {month} (about {year} years)")
