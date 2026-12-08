marks = [72, 45, 100, 58, 91]
passed =0
total =0
for i in marks:
    total += i
    if i >= 60:
        passed +=1
Average= total/len(marks)     

print(f"Passed: {passed}")        
print(f"Average: {Average}")

found_100 = False

for j in marks:
    if j==100:
        found_100 = True
print(f"Found 100: {found_100}")
