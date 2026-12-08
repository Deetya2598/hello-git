laps = 3
word = "IIM"
goal = 100
step = 30

for i in range(laps):
    print(f"Lap {i}")


for i in word:
    print(i)
    
saving =0
while saving<goal:
    saving += step
print(saving)
