fib = [0,1]

n = 12
for i in range(2,n):
    next_num = fib[-2] + fib[-1]  
    fib.append(next_num)
for term in fib:
    print(term, end=" ")
print()

while fib[-1]<=1_000_000:
    fib.append(fib[-1]+fib[-2])    
count = len(fib) -1
num = fib[-1]

ratio = fib[-1] / fib[-2]
print(f"Term {count} is {fib[-1]:,}, the first above a million")
print(f"Ratio of the last two terms: {ratio:.6f}")
