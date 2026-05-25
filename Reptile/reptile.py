from Reptile.CsvSave import CsvSave
from Reptile.Requests import Requests


class Reptile(Requests):
    @staticmethod
    def csv_save(filename, mode='r+',
                 encoding='gbk',
                 newline='',
                 **kwargs):
        return CsvSave(filename, mode=mode,
                       encoding=encoding,
                       newline=newline,
                       **kwargs)



Reptile.get('url')
f = Reptile.csv_save('data.csv', mode='w+')
# f.head([])
# f.writerow()

# 请求  保存  数据库连接  数据解析

