# Lab 3: Decisions and Loops: typed answers

## Exercise 1: Last lab, one more time

>>> s = "IIM Mumbai"
>>> s[4:7]
["Mum"]
>>> 0.1 * 3 == 0.3
[False]
>>> {"S01", "S02"} - {"S02", "S03"}
[{"S01"]

## Exercise 2: Which line prints?

(a)
score = 95
if score >= 60:
    print("D")
elif score >= 90:
    print("A")
# prints [D]

(b)
x = 7
if x > 5 and x % 2 == 0:
    print("big even")
elif x > 5:
    print("big odd")
else:
    print("small")
# prints [big odd]

(c)
day = "sun"
if day == "Sat" or day == "Sun":
    print("weekend")
else:
    print("weekday")
# prints [weekday]

## Exercise 6: Which inputs would you test?

"100"    [grade A]
"0"      [grade F]
" 90 "   [grade A]
""       [Please type a whole number.]
"89.5"   [Please type a whole number.]

## Exercise 7: What gets printed?

(a)
total = 0
for i in range(1, 5):
    total += i
print(total)
# prints [10]

(b)
n = 40
steps = 0
while n > 1:
    n //= 2
    steps += 1
print(steps, n)
# prints [5 1]

(c)
for i in range(6):
    if i % 2 == 0:
        continue
    print(i, end=" ")
# prints [1 3 5]

## Exercise 13: Valid or invalid?

(a) HELLO     [Valid]
(b) AB1020    [Valid]
(c) AB 123    [Invalid]
(d) A1        [Invalid]

## Exercise 15: Exit question 1

while over for loop, when we are not sure about the number of times the loop will have to run
In fibonacci ques
print the first 12 terms : knew that we have to run the loop for 10 times so we used for loop
didn't know on which position will be the first term greater than a million : while loop.

## Exercise 16: Exit question 2

1. Counting

## Exercise 17: Exit question 3

4. Rule 4: digits only at the end, and the first digit not 0

## Exercise 18: Exit question 4

1. "hello" greetings win ₹20 instead of ₹0, because every "hello" also starts with "h"
