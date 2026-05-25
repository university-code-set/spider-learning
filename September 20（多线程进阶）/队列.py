from queue import Queue

# 创建队列
q = Queue(5)# 队列的大小为5

# put 存放数据
# 如果存放的数据超出队列大小，那么程序暂停运行
# 当队列有空位时（有数据被取出），程序才会继续运行
q.put(1)
q.put(2, timeout=3)# 当队列满了之后超出时间限制，那么抛出异常
q.put(3, block=False)# 当队列满了之后抛出异常

# qsize() 查看队列大小
print(q.qsize())

# 取数据
print(q.get(timeout=3))
print(q.get(block=False))
print(q.get())

# 判断队列是否为空
if q.empty():
    print("空的")
if q.full():
    print("满的")




