annual_salary = 2_400_000
portion_saved = 0.30
total_cost = 15_000_000
annual_return = 0.07

down_payment = 0.2 * total_cost
monthly_saving = (annual_salary / 12) * portion_saved
monthly_return = annual_return / 12

month = 0
saving = 0.0

while saving < down_payment:
    saving = saving * (1 + monthly_return) + monthly_saving
    month += 1

print(month)
