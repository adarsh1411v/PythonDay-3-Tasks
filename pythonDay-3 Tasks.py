# 1. Print numbers from 1 to 50 using for loop
for i in range(1, 51):
    print(i)

# 2. Print even numbers from 1 to 100
for i in range(2, 101, 2):
    print(i)

# 3. Print odd numbers from 1 to 100
for i in range(1, 101, 2):
    print(i)

# 4. Print multiplication table of 7
for i in range(1, 11):
    print("7 x", i, "=", 7 * i)

# 5. Find sum of numbers from 1 to 100
total = 0
for i in range(1, 101):
    total += i
print("Sum =", total)

# 6. Print numbers in reverse from 50 to 1
for i in range(50, 0, -1):
    print(i)

# 7. Count how many numbers are divisible by 3 (1–100)
count = 0
for i in range(1, 101):
    if i % 3 == 0:
        count += 1
print("Count =", count)

# 8. Print squares of numbers from 1 to 10
for i in range(1, 11):
    print(i, "square =", i * i)

# 9. Print cube of first 10 numbers
for i in range(1, 11):
    print(i, "cube =", i ** 3)

#10. Take input n, print numbers from 1 to n
n = int(input("Enter a number: "))
for i in range(1, n + 1):
    print(i)




#11. Print numbers from 1 to 20 using while
i = 1
while i <= 20:
    print(i)
    i += 1

#12. Find factorial of a number using while
num = int(input("Enter a number: "))
fact = 1
i = 1

while i <= num:
    fact *= i
    i += 1

print("Factorial =", fact)

#13. Reverse a number using while
num = int(input("Enter a number: "))
rev = 0

while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num = num // 10

print("Reversed number =", rev)

#14. Count digits in a number
num = int(input("Enter a number: "))
count = 0

while num > 0:
    num = num // 10
    count += 1

print("Number of digits =", count)

#15. Keep asking input until user enters "stop"
text = ""

while text != "stop":
    text = input("Enter something: ")

print("Program stopped")



#16. printing pattern:-

for i in range(1, 5):
    for j in range(i):
        print("*", end="")
    print()

#17.Printing pattern:-

for i in range(1, 5):
    for j in range(1, i + 1):
        print(j, end="")
    print()

#18. Print multiplication table (1 to 5) using nested loop

for i in range(1, 6):
    print("Multiplication Table of", i)
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print()

#19. printing pattern:-

for i in range(3):
    print("A B C")

#20.printing pattern:-
i = 1
while i <= 9:
    print(i, i+1, i+2, sep="")
    i += 3

#21. Count total characters in a string

text = input("Enter a string: ")
print("Total characters:", len(text))

#22. Count vowels in a string

text = input("Enter a string: ").lower()
count = 0

for x in text:
    if x in "aeiou":
        count += 1

print("Total vowels:", count)

#24. Reverse a string using loop

text = input("Enter a string: ")
rev = ""

for x in text:
    rev = x + rev

print("Reversed string:", rev)

#25. Check if string is palindrome

text = input("Enter a string: ")
rev = ""

for x in text:
    rev = x + rev

if text == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

#26. Print first 5 characters of a string

text = input("Enter a string: ")
print("First 5 characters:", text[:5])

#27. Print last 3 characters

text = input("Enter a string: ")
print("Last 3 characters:", text[-3:])

#28. Print string in reverse using slicing

text = input("Enter a string: ")
print("Reversed string:", text[::-1])

#29. Print every 2nd character

text = input("Enter a string: ")
print("Every 2nd character:", text[::2])

#30. Remove first and last character from string

text = input("Enter a string: ")
print("After removing first and last character:", text[1:-1])

#31. Create a list of 5 numbers and print sum

numbers = [10, 20, 30, 40, 50]
total = 0
for i in numbers:
    total = total + i
print("Sum =", total)

#32. Find maximum value in list

numbers = [10, 20, 30, 40, 50]
max = numbers[0]
for i in numbers:
    if i > max:
        max = i
print("Max value =", max)

#33. Find minimum value in list

numbers = [10, 20, 30, 40, 50]
min = numbers[0]
for i in numbers:
    if i < min:
        min = i
print("Min value =", min)

#34. Count total elements in list

numbers = [10, 20, 30, 40, 50]
count = 0
for i in numbers:
    count = count + 1
print("Total elements =", count)

#35. Check if element exists in list

numbers = [10, 20, 30, 40, 50]
x = 30
if x in numbers:
    print("Element exists in list")
else:
    print("Element does not exist in list")

#36. Add 3 elements using append()

list = []
list.append(10)
list.append(20)
list.append(30)
print("List is:", list)

#37. Insert element at specific index

list = [10, 20, 40, 50]
list.insert(2, 30)
print("List is:", list)

#38. Remove element using remove()

list = [10, 20, 30, 40, 50]
list.remove(30)
print("List is:", list)

#39. Reverse list without using .reverse()

list = [10, 20, 30, 40, 50]
newlist = list[::-1]
print("Reversed list is:", newlist)

#40. Sort list without using .sort()
mylist = [50, 20, 40, 10, 30]
newlist = sorted(mylist)
print("Sorted list is:", newlist)
