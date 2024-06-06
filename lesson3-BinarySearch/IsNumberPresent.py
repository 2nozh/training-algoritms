import time


def getTime(fun):
    def wrap(*args, **kwargs):
        t1 = time.time() * 1000
        result = fun(*args, **kwargs)
        t2 = time.time() * 1000
        print("time :", t2 - t1)
        return result

    return wrap


# Есть упорядоченный массив целых чисел arr, нужно определить, есть ли в нём число X.
@getTime
def isXpresent1(arr, x):
    if x in arr:
        return True
    else:
        return False


@getTime
def isXpresent2(arr, x):
    for i in range(0, arr.__len__()):
        if x == arr[i]:
            return True
    return False


@getTime
def isXpresent3(arr, x):
    # extra arr operations
    subarr = arr
    while subarr.__len__() != 1:
        center = round(subarr.__len__() / 2)
        if x == subarr[center]:
            return True
        if x > subarr[center]:
            subarr = subarr[center:subarr.__len__()]
        else:
            subarr = subarr[0:center]
    return False


@getTime
def isXpresent(arr, x):
    start = 0
    end = arr.__len__()
    while end - start > 1:
        center = round((end + start) / 2)
        if x == arr[center]:
            print("index ", center)
            return True
        if x > arr[center]:
            start = center
        else:
            end = center
    return False


def getArraySized(len):
    return [*range(1, len)]


if __name__ == '__main__':
    print(isXpresent(getArraySized(100), 4))
