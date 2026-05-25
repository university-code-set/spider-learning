from time import time as decorator_time


def run_time(func_name):
    '''
    获取模块运行的时间 输入运行的模块名称
    :param func_name:
    :param func:
    :return:
    '''

    def wrapper(func):
        def inner(*args):
            start = decorator_time()
            res = func(*args)
            print(f'<func_name>:{func_name}  <time>:{decorator_time() - start}s')
            # Global.log.info(f'{func_name}<time>{decorator_time() - start}s')
            return res

        return inner

    return wrapper

