# Задача: дана бинарная строка длины N, состоящая только из нулей и единиц. Гарантируется, что самый левый её элемент 0, а самый правый — 1.
# Найдите любое вхождение подстроки “01”.
def get01(str):
    start, end = 0, len(str)
    while (str[start:start + 2] != '01'):
        mid = (start + end) // 2
        if str[mid] == '0':
            start = mid
        else:
            end = mid
    return start


if __name__ == '__main__':
    print(get01('0000000111111110111101'))
