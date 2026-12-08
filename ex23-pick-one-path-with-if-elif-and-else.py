score = int(input("Score: "))

# TODO: pick the grade with if, elif and else, then print it
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
else:
    grade = "C or below"
print(grade)
