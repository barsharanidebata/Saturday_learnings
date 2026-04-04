# #1.vowel_count
# text = "hello world"
# count = 0
#
# for ch in text:
#     if ch in "aeiou":
#         count += 1
#
# print("Vowels:", count)
#
#
#
# #2.factorial
# n = 5
# fact = 1
#
# while n > 0:
#     fact *= n
#     n -= 1
#
# print("Factorial:", fact)
#
#
#
# #3.Prime number
# num = int(input("Enter number:"))
# if num<=1:
#     print("not prime")
# else:
#     for i in range(2, num):
#         if num % i == 0:
#             print("not prime")
#             break
#     else:
#         print("prime")
#
#
#
# #4.Pallindrome
# num = int(input("enter a digit: "))
# original = num
# rev = 0
# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num = num // 10
#
# if original == rev:
#     print("pallindrom")
# else:
#     print("not pallindrome")
#
#
# #5.Pallidrom alternative way
# text = "madam"
#
# if text == text[::-1]:
#     print("Palindrome")
# else:
#     print("Not Palindrome")
#
#
#
# #6.armstrong number
# num = int(input("enter  number: "))
# original = num
# sum = 0
# n = len(str(num))
#
# while num > 0:
#     digit = num % 10
#     sum += digit ** n
#     num = num // 10
#
# if sum == original:
#     print("armstrong")
# else:
#     print("not armstrong")
#
#
# #7.list Sum
# numbers = [1, 2, 3, 4]
# total = 0
# for num in numbers:
#     total += num
# print("Total:", total)
#
#
#
# #8.Find max in list
# lst = [10, 50, 30, 20]
# max_val = lst[0]
#
# for num in lst:
#     if num > max_val:
#         max_val = num
#
# print("Max:", max_val)
#
#
#
# #9.word count using dictionary
# text = "apple banana apple"
# words = text.split()
# count = {}
#
# for word in words:
#     if word in count:
#         count[word] += 1
#     else:
#         count[word] = 1
#
# print(count)
#
#
# #10.Reverse
# num = 589
# rev = 0
#
# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num = num // 10
# print(rev)
#
#
#
# #11.duplicate ditection
# arr = [1,2,3,4,5,2,2,1]
# seen = set()
# duplicate = set()
#
# for i in arr:
#     if i in seen:
#         duplicate.add(i)
#     else:
#         seen.add(i)
# print(seen)
# print(duplicate)
#
#
#
# #12.simple calculator using (if-elif)
# a = 10
# b = 5
# op = "+"
#
# if op == "+":
#     print(a + b)
# elif op == "-":
#     print(a - b)
# elif op == "*":
#     print(a * b)
# else:
#     print(a / b)
#
#
#
# #13.count even and odd number
# lst = [1, 2, 3, 4, 5, 6]
# even = odd = 0
#
# for num in lst:
#     if num % 2 == 0:
#         even += 1
#     else:
#         odd += 1
# print("Even:", even, "Odd:", odd)
#
#
#
# #14.Right angle pattern
# for i in range(1, 6):
#     print("*" * i)
#
# #15.Remove duplicate from list
# lst = [1, 2, 2, 3, 4, 4]
# unique = []
# for num in lst:
#     if num not in unique:
#         unique.append(num)
# print(unique)
#
#
# #16.Inverted Triangle
# for i in range(5, 0, -1):
#     print("*" * i)
#
#
#
# #17.Leap Year
# year = int(input("Enter year: "))
#
# if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
#     print("Leap Year")
# else:
#     print("Not a Leap Year")
#
#
#
# #18. Role-based access
# role = input("Enter role (admin/user/manager): ")
#
# match role:
#     case "admin":
#         print("Full Access Granted")
#     case "manager":
#         print("Limited Access Granted")
#     case "user":
#         print("Basic Access Granted")
#     case _:
#         print("Access Denied")
#



rows = 4
cols = 6

for i in range(rows):
    row = ""
    for j in range(cols):
        if i == 0 or i == rows - 1 or j == cols - 1:
            row += "*"
        else:
            row += " "
    print(row)

