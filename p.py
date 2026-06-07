# lst = [10, 15, 22, 31, 44]

# even = []
# odd = []

# for num in lst:
#     if num % 2 == 0:
#         even.append(num)
#     else:
#         odd.append(num)

# print("Even:", even)
# print("Odd:", odd)


a = [3, 8, 5, 4]

largest = a[0]
# second_largest = a[0]
# smallest = a[0]
for num in a:
    if num > largest:
    #     second_largest = largest
     largest = num
    # elif(num > second_largest and num != largest):
    #     second_largest = num

    if num< smallest:
          smallest = num

print("largest Number=", largest)
# print(second_largest)
# print(smallest)


# lst = [5, -2, 8, -7, 0, 3, -1]
# positive = 0
# negative = 0

# for num in lst:
#     if num > 0:
#         positive += 1
#     elif num < 0:
#         negative += 1

# print("Positive numbers:", positive)
# print("Negative numbers:", negative)

# lst = [10, 15, 22, 31, 44]

# for num in lst:
#     if num % 5 == 0:
#      print("is Even", num)
#     elif num % 11 == 0:
#       print("good")
#     else:
#         print("odd", num)


# odd numbers

# a = [1, 3, 6, 8, 9, 10]
# for num in a:
#     if num % 2 == 0:
#         print("odd number=", num)
#     else:
#         if num != 1:
#             print("good")
