#UZEAR SHEIKH
#ENROLL NO - 0157AL231219


# Basic If–Else Problems 

# 1. Write a program to check whether a number is positive, negative, or zero.
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 2. Write a program to check whether a number is even or odd.
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 3. Write a program to check if a given year is a leap year or not.
year = int(input("Enter a year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 4. Write a program to find the greatest of two numbers.
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
if a > b:
    print("Greatest:", a)
else:
    print("Greatest:", b)


# 5. Write a program to check whether a person is eligible to vote (age >= 18).
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible")


# 6. Write a program to check whether a given character is a vowel or consonant.
ch = input("Enter a character: ").lower()  #python is case sensitivye
if ch in "aeiou":
    print("Vowel")
else:
    print("Consonant")


# 7. Write a program to check if a number is divisible by 5.
num = int(input("Enter a number: "))
if num % 5 == 0:
    print("Divisible by 5")
else:
    print("Not divisible by 5")


# 8. Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.
num = int(input("Enter a number: "))
if -9 <= num <= 9:
    print("Single digit")
elif -99 <= num <= 99:
    print("Twodigit")
else:
    print("More than two digit")


# 9. Write a program to check whether a student has passed or failed (passing marks = 40).
marks = int(input("Enter marks: "))
if marks >= 40:
    print("Pass")
else:
    print("Fail")


# 10. Write a program to find whether the entered number is a multiple of both 3 and 7.
num = int(input("Enter a number: "))
if num % 3 == 0 and num % 7 == 0:
    print("Multiple of both 3 and 7")
else:
    print("Not a multiple of both")



# Ladder If & Nested If problems

# 1. Write a program to find the greatest among three numbers.
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))

if a >= b and a >= c:
    print("Greatest:", a)
elif b >= a and b >= c:
    print("Greatest:", b)
else:
    print("Greatest:", c)


# 2. Write a program to classify a person based on age.
age = int(input("Enter age: "))
if age < 13:
    print("Child")
elif 13<age <= 19:
    print("Teenager")
elif 19< age <= 59:
    print("Adult")
else:
    print("Senior")


# 3. Write a program to assign grades based on marks.
marks = int(input("Enter marks: "))
if 90 <= marks <= 100:
    print("Grade A")
elif 75 <= marks <= 89:
    print("Grade B")
elif 50 <= marks <= 74:
    print("Grade C")
elif 35 <= marks <= 49:
    print("Grade D")
else:
    print("Fail")


# 4. Write a program to check the type of triangle.
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))

if a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")


# 5. Write a program to check if a character is uppercase, lowercase, digit, or special symbol.
ch = input("Enter a character: ")
if ch.isupper():
    print("Uppercase")
elif ch.islower():
    print("Lowercase")
elif ch.isdigit():
    print("Digit")
else:
    print("Special symbol")


# 6. Write a program to calculate electricity bill based on units.
units = int(input("Enter units consumed: "))
if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10
print("Bill:", bill)


# 7. Write a program to determine the largest of four numbers using nested if.
a = int(input("Enter 1st number:"))
b = int(input("Enter 2nd number:"))
c = int(input("Enter 3rd number:"))
d = int(input("Enter 4th number:"))
if a > b:
    if a > c:
        if a > d:
            print("Largest:", a)
        else:
            print("Largest:", d)
    else:
        if c > d:
            print("Largest:", c)
        else:
            print("Largest:", d)
else:
    if b > c:
        if b > d:
            print("Largest:", b)
        else:
            print("Largest:", d)
    else:
        if c > d:
            print("Largest:", c)
        else:
            print("Largest:", d)


# 8. Write a program to check if a given year is a century year and also a leap year.
year = int(input("Enter a year: "))
if year % 100 == 0:
    if (year % 400 == 0):
        print("Century Leap Year")
    else:
        print("Century but Not Leap Year")
else:
    print("Not a Century Year")


# 9. Write a program to classify BMI value.
bmi = float(input("Enter BMI: "))
if bmi < 18.5:
    print("Underweight")
elif bmi <= 24.9:
    print("Normal")
elif bmi <= 29.9:
    print("Overweight")
else:
    print("Obese")


# 10. Write a program to display the smallest number among three using nested if.
a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))
if a < b:
    if a < c:
        print("Smallest:", a)
    else:
        print("Smallest:", c)
else:
    if b < c:
        print("Smallest:", b)
    else:
        print("Smallest:", c)



# For Loop Problems

# 1. Write a program using a for loop to print all Armstrong numbers between 100 and 999.
for num in range(100, 1000):
    s = sum(int(d)**3 for d in str(num))
    if s == num:
        print(num, end=" ")
print()


# 2. Write a program to generate and display the first n prime numbers.
n = int(input("Enter n: "))
count = 0
num = 2
while count < n:
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end=" ")
        count += 1
    num += 1
print()


# 3. Write a program to display all numbers from 1 to 500 divisible by 3, but sum of digits <= 10.
for num in range(1, 501):
    if num % 3 == 0:
        if sum(int(d) for d in str(num)) <= 10:
            print(num, end=" ")
print()


# 4. Write a program using a for loop to print a pyramid of stars of height n.
n = int(input("Enter height: "))
for i in range(n):
    print("*" * (2*i + 1))


# 5. Write a program to accept a string and check whether it is a pangram.
string = input("Enter a string: ").lower()
alphabet = "abcdefghijklmnopqrstuvwxyz"

is_pangram = True  

for i in alphabet:
    if i not in string:  
        is_pangram = False
        break

if is_pangram:
    print("It is a pangram")
else:
    print("It is not a pangram")





# 6. Write a program using a for loop to print all twin primes between 1 and 100.
for num in range(2, 101):
    
    prime1 = True
    for i in range(2, num):
        if num % i == 0:
            prime1 = False
            break

    if prime1:
        next_num = num + 2
        if next_num <= 100:  
            prime2 = True
            for j in range(2, next_num):
                if next_num % j == 0:
                    prime2 = False
                    break

            if prime2:
                print(num, next_num)

# 7. Write a program that accepts a number and prints whether it is a Harshad number.
num = int(input("Enter a number: "))
s = sum(int(d) for d in str(num))
if num % s == 0:
    print("Harshad Number")
else:
    print("Not Harshad Number")

# 8. Write a program to generate Pascal’s Triangle up to n rows.
n = int(input("Enter rows: "))
for i in range(n):
    num = 1
    for j in range(i+1):
        print(num, end=" ")
        num = num * (i - j) // (j + 1)
    print()


# 9. Write a program using a for loop to display the sum of the series 1^2 + 2^2 + ... + n^2.
n = int(input("Enter n: "))
s = 0
for i in range(1, n+1):
    s += i*i
print("Sum:", s)


# 10. Write a program that accepts a number and prints whether it is a Strong number.
num = int(input("Enter a number: "))
temp = num
sum = 0
  
for i in str(num):
    digit = int(i)

   
    fact = 1
    for j in range(1, digit + 1):
        fact *= j

   
    sum += fact


if sum == temp:
    print("Strong Number")
else:
    print("Not Strong Number")

#while loop prolems
#1 Reverse a Number and Check if Prime
num = int(input("Enter a number: "))
temp = num
rev = 0
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10

n = rev
is_prime = True
if n < 2:
    is_prime = False
else:
    i = 2
    while i * i <= n:
        if n % i == 0:
            is_prime = False
            break
        i += 1
print("Original:", num)
print("Reverse:", rev)
if is_prime:
    print("Yes, reversed number is Prime")
else:
    print("No, reversed number is not Prime")


#2 Accept numbers until sum of digits of all numbers > 100
res = 0
while res <= 100:
    num = int(input("\nEnter a number: "))
    temp = num
    while temp > 0:
        res+= temp % 10
        temp //= 10
    print("Current digit sum:",res)
print("Stop| Sum of digits exceeded 100.")


#3 Duck Number check
num = input("Enter a number: ")
if num[0] == "0":
    print("Not a Duck number")
else:
    i = 0
    found = False
    while i < len(num):
        if num[i] == "0":
            found = True
            break
        i += 1
    if found:
        print("Duck number")
    else:
        print("Not a Duck number")


#4 Happy Number
num = int(input("Enter a num: "))
seen = set()
temp = num
while temp != 1 and temp not in seen:
    seen.add(temp)
    sum_sq = 0
    while temp > 0:
        digit = temp % 10
        sum_sq += digit * digit
        temp //= 10
    temp = sum_sq
if temp == 1:
    print(num, "is Happy number :)")
else:
    print(num, "is Not a Happy number :(")


#5 Largest Prime Factor
num = int(input("\nEnter number to find largest prime factor: "))
n = num
factor = 2
largest = -1
while n > 1:
    while n % factor == 0:
        largest = factor
        n //= factor
    factor += 1
print("Largest prime factor of", num, "is", largest)


#6 Repeat until palindrome
while True:
    s = input("\nEnter a string: ")
    if s == s[::-1]:
        print("Palindrome found:", s)
        break
    else:
        print("Not palindrome, try again.")


#7 Digital Root
num = int(input("Enter a number: "))
while num >= 10:
    sum_d = 0
    temp = num
    while temp > 0:
        sum_d += temp % 10
        temp //= 10
    num = sum_d
print("Digital Root:", num)


#8 Collatz Sequence
num = int(input("Enter a number for Collatz seq: "))
while num != 1:
    print(num, end=" -> ")
    if num % 2 == 0:
        num //= 2
    else:
        num = 3 * num + 1
print(1)


#9 Kaprekar Number
num = int(input("Enter a number: "))
sq = num * num
s = str(sq)
d = len(str(num))
right = int(s[-d:]) if d <= len(s) else 0
left = int(s[:-d]) if s[:-d] else 0
if left + right == num:
    print(num, "is Kaprekar number")
else:
    print(num, "is Not Kaprekar number")


#10 ATM Simulation
balance = 1000
while True:   # loop tb tk chalega jb tk break na mile
    
    print("1. Check balance")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        print("Balance:", balance)
    elif choice == "2":
        amt = int(input("Enter amount to deposit: "))
        balance += amt
        print("Deposited:", amt, "New balance:", balance)
    elif choice == "3":
        amt = int(input("Enter amount to withdraw: "))
        if amt <= balance:
            balance -= amt
            print("Withdrew:", amt, "Remaining balance:", balance)
        else:
            print("Insufficient balance!")
    elif choice == "4":
        print("Thanks for using ATM")
        break  #sab hogaya to break warna code rukega nhi or bar bar run hota rahega kyuki while true: use kra hai apan ne
    
    else:
        print("Invalid choice!")
