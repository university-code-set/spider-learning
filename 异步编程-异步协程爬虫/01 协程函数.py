"""
协程的执行任务里不能包含影响异步的模块，否则异步不能实现，如requests等
协程函数：在普通函数前加上async的函数成为协程函数，协程函数的使用要先创建携程对象
"""
import asyncio


async def output(content):  # 协程函数
    print(content)
    return "执行完毕"

asyncio.run(output('我是一个协程函数'))  # 协程函数的调用要依赖asyncio库的run()函数
