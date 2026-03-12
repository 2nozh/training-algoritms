import time


def get_time(func):
    def wrapper(*args,**kwargs):
        t1=time.time()
        res=func(*args,**kwargs)
        t2=time.time()
        print("TIME:",t2-t1)
        return res
    return wrapper
@get_time
def process_packets(size, n, packets):
    res=[]
    for _ in range(n):
        res.append(0)
    queue=[]
    time=0
    current_packet=0
    proc_free_time=0

    while current_packet<n or len(queue)>0:
        print(f"TIME: {time}")
        if current_packet<n:
            arr_time, proc_time =packets[current_packet]

            print(f"cur packet {current_packet}")
            if arr_time==time:
                if len(queue)<size:
                    queue.append([current_packet,proc_time])
                    print(f"appending {current_packet} to queue, now queue is {queue}")
                    current_packet += 1
                else:
                    res[current_packet]=-1
                    current_packet+=1
                    print(f"appending {current_packet} failed")
        #processing
        if len(queue)>0 and time>=proc_free_time:
            idx,proc_time=queue[0]
            res[idx]=time
            proc_free_time=time+proc_time
            queue=queue[1:]
            print(f"took {idx} from queue, now queue is {queue}")
        time+=1
        if arr_time>time and (proc_free_time>time or proc_free_time==0):
            if proc_free_time>0:
                time=min(arr_time,proc_free_time)
            else:
                time=arr_time
    return res

def process_packets_save(size, n, packets):
    res=[]
    for _ in range(n):
        res.append(0)
    queue=[]
    time=0
    current_packet=0
    proc_free_time=0
    block=False
    while current_packet<n or len(queue)>0:
        print(f"TIME: {time}, proc free {proc_free_time}")
        if current_packet<n:
            if time > packets[current_packet][0]:
                time -= 1
                if proc_free_time>time:
                    block=True
                print(f"TIME: {time}")
            arr_time, proc_time =packets[current_packet]
            print(f"cur packet {current_packet}")
            if arr_time==time:
                if len(queue)<size and not block:
                    queue.append([current_packet,proc_time])
                    block=True
                    print(f"appending {current_packet} to queue, now queue is {queue}")
                    current_packet += 1
                else:
                    res[current_packet]=-1
                    current_packet+=1
                    print(f"appending {current_packet} failed")
        if len(queue)>0 and time>=proc_free_time:
            idx,proc_time=queue[0]
            res[idx]=time
            proc_free_time=time+proc_time
            queue=queue[1:]
            block=False
            print(f"took {idx} from queue, now queue is {queue}")
        time+=1
        block=False
        if arr_time>time and (proc_free_time>time or proc_free_time==0):
            if proc_free_time>0:
                time=min(arr_time,proc_free_time)
            else:
                time=arr_time
    return res
"""
size,n=[int(x) for x in input().split(" ")]
arr=[]
for _ in range(n):
    arr.append([int(x) for x in input().split(" ")])
print(process_packets(size,n,arr))
"""

#999999 1000000 1000000 - 1 - 1
#print(process_packets_save(1,5,[[999999,1],[1000000,0],[1000000,1],[1000000,0],[1000000,0]]))
#2 11 -1 19 21
print(process_packets_save(2,5,[[2,9],[4,8],[10,9],[15,2],[19,1]]))
