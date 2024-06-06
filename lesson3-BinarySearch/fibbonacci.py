def fib1(n):
    arr = [1, 1]
    for i in range(0, n):
        next = arr[-2] + arr[-1]
        arr.append(next)
    return arr


def fib2(n):
    if (n <= 1):
        return 1
    return fib2(n - 2) + fib2(n - 1)


if __name__ == '__main__':
    print(fib2(3))
