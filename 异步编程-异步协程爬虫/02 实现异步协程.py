"""
实现异步协程

asyncio.run()
用于运行最高级入口点，如main()协程

await关键字
等待一个协程，等待这个协程返回结果后继续运行下面的代码

asyncio.create_task()
将一个协程包装为一个任务并且并发地调度协程

new_event_loop()
创建一个协程对象

set_event_loop(协程对象)
设置事件循环

run_until_complete(协程主函数)
运行协程主函数

asyncio.wait(任务列表)
执行任务列表
*任务列表必须是一个可迭代对象
"""
import asyncio


async def output(num):
    print(num)
    await asyncio.sleep(2)  # 模拟io阻塞


async def main():
    tasks = [asyncio.create_task(output(i)) for i in range(1, 6)]
    await asyncio.wait(tasks)
    # for task in tasks:  第二种写法
    #     await task  # 等待任务列表执行完毕

# asyncio.run(main())  此写法不建议

# Python3.10以后的版本推荐的写法
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
loop.run_until_complete(main())

# Python3.10以前的写法
# c = output("我是一个异步函数")
# task = asyncio.ensure_future(c)
# loop = asyncio.get_event_loop()
# loop.run_until_complete(task)
