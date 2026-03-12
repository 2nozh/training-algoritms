def wrong_realization_find_min_in_window(arr, m):
    res = []
    st_base = list()
    st_minimum = list()
    st_base.append(arr[0])
    st_minimum.append(arr[0])
    for i in range(1, len(arr)):
        st_base.append(arr[i])
        last_minimum = st_minimum.pop()
        st_minimum.append(last_minimum)
        if arr[i] < last_minimum:
            st_minimum.append(arr[i])
        else:
            st_minimum.append(last_minimum)
    for i in range(0, len(arr), m):
        res.append(st_minimum[i])
    return res


# дан массив чисел размера n и размер окна m, посчитать минимум для каждого окна в массиве
def find_min_in_window(arr, m):
    res = []
    stack_min = []

    for i in range(0, len(arr)):
        if i == 0 or i % m == 0:
            if len(stack_min) > 0:
                res.append(stack_min[-1])
            stack_min = []
            stack_min.append(arr[i])
            continue
        if arr[i] < stack_min[-1]:
            stack_min.append(arr[i])
        else:
            stack_min.append(stack_min[-1])
    return res

## not optimal
def wrong_realization_0_find_min_in_window(arr,m):
    current=[]
    res=[]
    for i in range(0,m):
        current.append(arr[i])
    res.append(min(current))
    for i in range(m,len(arr)):
        current=current[1:]
        current.append(arr[i])
        res.append(min(current))
    return res

def find_min_in_window_last(arr,m):
    res=[]
    inp=[]
    inp_min=[]
    outp=[]
    outp_min=[]
    inp.append(arr[0])
    inp_min.append(arr[0])
    for i in range(1,m):
        inp.append(arr[i])
        if arr[i]<inp_min[len(inp_min)-1]:
            inp_min.append(arr[i])
        else:
            inp_min.append(inp_min[len(inp_min)-1])
    for i in range(m,len(arr)):
        new_value=arr[i]
        #for every new num
        #saving and empt minimum
        res.append(inp_min.pop())
        inp_min = []
        #start reordering
        #push away old value
        last = inp.pop()
        outp.append(last)
        outp_min.append(last)
        while len(inp)>0:
            current = inp.pop()
            outp.append(current)
            if current<last:
                outp_min.append(current)
                last=current
            else:
                outp_min.append(last)
        #last num to trash
        outp.pop()
        outp_min.pop()
        #reverting to input stack
        outp_min=[]
        last=outp.pop()
        inp.append(last)
        inp_min.append(last)
        while len(outp)>0:
            current=outp.pop()
            inp.append(current)
            if current<last:
                inp_min.append(current)
                last=current
            else:
                inp_min.append(last)
        inp.append(new_value)
        if new_value < last:
            inp_min.append(new_value)
            last = new_value
        else:
            inp_min.append(last)
    return res








print(find_min_in_window_last([5,1,3,2,4,6,1,7,3,2,3], 3))
#2311500    211100
