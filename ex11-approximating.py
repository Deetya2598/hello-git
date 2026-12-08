
import math
pi = round(math.pi,10)

pi_mardhva_Leibniz =0
for n in range(1000):
     t = 4 * ((-1)**n / (2*n +1))
     pi_mardhva_Leibniz +=t
value1 = round(pi_mardhva_Leibniz,10)
error1 = abs(value1 - pi)

pi_Nilakantha =3
count =2
k=2
x=1
while abs(pi_Nilakantha - pi) >= 1e-9:
    pi_Nilakantha +=  ((-1)**(x+1) * 4/((k)*(k+1)*(k+2)))
    count +=1
    k+=2
    x+=1
value2 = round(pi_Nilakantha,10)
error2 = abs(value2 - pi)

print(f"Madhava, 1,000 terms:  {value1}  error {error1:.1e}")
print(f"Nilakantha, {count} terms: {value2}  error {error2:.1e}")
