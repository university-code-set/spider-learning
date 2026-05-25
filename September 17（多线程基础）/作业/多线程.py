import threading

lock = threading.Lock()
def func(data):
    lock.acquire()
    for i in range(10):
        print(data)
    lock.release()
for j in ["a", "b", "c", "d"]:
    t = threading.Thread(target=func, args=(j, ))
    t.start()












