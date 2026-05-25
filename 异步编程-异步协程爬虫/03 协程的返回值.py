import asyncio
import time


async def output(num):
    # await asyncio.sleep(1)
    # time.sleep(1)
    return "我执行完了%s" % num


async def main():
    tasks = [asyncio.create_task(output(i)) for i in range(5)]
    result = await asyncio.gather(*tasks, return_exceptions=True)
    print(result)


if __name__ == '__main__':
    asyncio.run(main())
