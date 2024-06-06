# нужно найти максимальное число одинаковых подряд идущих символов в строке.
def find_max_count(str):
    current = ''
    max_count = 0
    for start in range(0, str.__len__()):
        current = str[start]
        count = 0
        for end in range(start, str.__len__()):
            if current == str[end]:
                count += 1
            else:
                break
        if (count > max_count):
            max_count = count
    return max_count


# Дан массив целых чисел arr и целое число X. Определите, существует ли в массиве такой непрерывный подмассив, что сумма его элементов равна X.
def find_subarray_sum(arr, x):
    for start in range(0, arr.__len__()):
        sum = arr[start]
        for end in range(start + 1, arr.__len__()):
            if sum == x:
                print(start, end, sep=",")
                return True
            else:
                sum += arr[end]


if __name__ == '__main__':
    print(find_subarray_sum([-3, 10, 3, 3, 1, 4, 5, 6, 7, 8], 7))
