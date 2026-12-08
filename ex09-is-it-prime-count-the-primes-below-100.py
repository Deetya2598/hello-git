# Is it prime? Then count the primes below 100.

n = int(input("Number: "))
import math
if n<=1:
    is_prime = False
else: 
    is_prime = True
    for i in range(2,n):
        if n%i==0:
            is_prime = False 
        
if is_prime:        
    print(f"{n} is prime")    
else:
    print(f"{n} is not prime")
    
count =0
x = 2
while x < 100:
    prime_x = True
    for i in range(2, x):
        if x % i == 0:
            prime_x = False
            break
    if prime_x:
        count += 1
    x += 1  # Crucial: increment x so the while loop moves forward

print(f"Primes below 100: {count}")
