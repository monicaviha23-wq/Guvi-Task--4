#1.
A = [10, 501, 22, 37, 100, 999, 87, 351]
even_numbers = []
odd_numbers = []
for num in A:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)
print('odd number :', odd_numbers)
print('even number :', even_numbers)

#2.
numbers = [10, 501, 22, 37, 100, 999, 87, 351]
prime_list = []
for num in numbers:
    if num <= 1:
        continue
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        prime_list.append(num)
prime_count = len(prime_list)
print("Prime Numbers List:", prime_list)
print("Total Count of Prime Numbers:", prime_count)

#3.
numbers = [10, 501, 22, 37, 100, 999, 87, 351]
happy_numbers_list = []
for original_num in numbers:
    num = original_num
    seen_numbers = set()
    while num != 1 and num not in seen_numbers:
        num = sum(int(digit) ** 2 for digit in str(num))
        seen_numbers.add(num)
    if num == 1:
        happy_numbers_list.append(original_num)

happy_count = len(happy_numbers_list)

print("Happy Numbers found:", happy_numbers_list)
print("Total count of Happy Numbers:", happy_count)

#4.
number = [10, 501, 22, 37, 100, 999, 87, 351]
first_and_last_number = []
for number in numbers:
    num= int(str(number)[0])+ int(str(number)[-1])
    first_and_last_number.append(num)

print("Sum of first and last digit of integer :", first_and_last_number)

#5.
target = 10
coins = [1, 2, 5, 10]
combinations = []
for c1 in range(2):
    for c2 in range(3):
        for c5 in range(6):
            for c10 in range(11):
                total = (c10 * 1) + (c5 * 2) + (c2 * 5) + (c1 * 10)
                if total == target:
                    current_way = ([10] * c10) + ([5] * c5) + ([2] * c2) + ([1] * c1)
                    combinations.append(current_way)
print(f"Total number of ways: {len(combinations)}\n")
print("The combinations are:")
for way in combinations:
    print(way)
#6
A= [1,2,3,4,5,6,7,8,9,10]
B=[2,4,6,8,10,12,14,16,18,20]
C=[3,6,9,12,15,18,21,24,27,30]

Duplicate = []
for num in A:
    if num in B and num in C:
        Duplicate.append(num)
print("Number that is duplicate in all list:", Duplicate)

#7
B= [1,2,3,4,5,6,7,16,1,2,3,5]
C=[2,4,6,8,10,8,4,7,2,6]
D=[3,6,9,12,15,18,21,24,27,30,3,15,21]

non_repeating_B =[]
non_repeating_C= []
non_repeating_D = []
#B List
for num in B:
    if B.count(num) == 1:
        non_repeating_B.append(num)
print(non_repeating_B)
Firstnum= non_repeating_B[0]
print("the first non repeating number B:" + str(Firstnum))
# C list
for num in C:
    if C.count(num) == 1:
        non_repeating_C.append(num)
print(non_repeating_C)
Fristnum= non_repeating_C[0]
print("the first non repeating number C:" + str(Fristnum))
#D list
for num in D:
    if D.count(num) == 1:
        non_repeating_D.append(num)
print(non_repeating_D)
Firstnum= non_repeating_D[0]
print("the first non repeating number D :" + str(Firstnum))

#8 1 method
E= [6,7,10,56,99,134,89,3,18,56,9]
# minimum_number =[]
# sorted_E= sorted(E)
# print(sorted_E)
# print("the minimum number in rate is:" + str(sorted_E[0]))
#2 method
minimum = E[0]
for num in E:
    if num < minimum:
        minimum = num
print("Minimum element:", minimum)
sorted_E = sorted(E)
print(sorted_E)

#9
Given_value= [10,20,30,9]
Value = 59
for i in range(len(Given_value)):
    for j in range(i+1,len(Given_value)):
        for k in range(j+1,len(Given_value)):
            if Given_value [i] + Given_value [j] + Given_value [k] == Value:
                print("Triplet found:", Given_value[i], Given_value[j], Given_value[k])

#.10
numbers = [4, 2, -3, 1, 6]

found = False

for i in range(len(numbers)):
    total = 0
    for j in range(i, len(numbers)):
        total = total + numbers[j]

        if total == 0:
            print("Sub-list found:", numbers[i:j+1])
            found = True
            break

    if found:
        break

if not found:
    print("No sub-list with sum 0 found")



























