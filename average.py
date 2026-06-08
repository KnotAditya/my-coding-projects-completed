num = int(input('How many numbers: '))
sum_total = 0
for n in range(num):
    numbers = float(input('Enter number : '))
    sum_total += numbers
avg = sum_total/num
print('Average of ', num, ' numbers is :', avg)