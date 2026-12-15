def sum_args(*args):
    sum = 0
    for arg in args:
        sum += arg
    return sum

print(sum_args(1, 2, 3))

print(sum_args(5))

print(sum_args())