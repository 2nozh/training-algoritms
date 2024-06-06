import math


# XLOG2X=Y
def getLogar(y):
    left = 0
    right = 30
    for _ in range(20):
        mid = (left + right) // 2
        result = mid * math.log2(mid)
        if result < y:
            left = mid
        if result > y:
            right = mid
    return mid


if __name__ == '__main__':
    print(getLogar(8))
