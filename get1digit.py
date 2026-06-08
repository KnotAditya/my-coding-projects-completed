def digital_root(n):
    while n >= 10:
        n = sum(int(i) for i in str(n))
    return n

number = input("User: ")
initial_sum = sum(int(i) for i in str(number))
result = digital_root(initial_sum)
print(result)