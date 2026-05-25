# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

import pymysql
class MySqlSavePipeline:
    def __init__(self):
        # 打开数据库连接
        self.db = pymysql.connect(host='localhost',
                             user='root',
                             password='000000',
                             database='liajiawang_ershoufang'
                             )

        # 使用cursor()方法获取操作游标
        self.cursor = self.db.cursor()
    def process_item(self, item, spider):
        sql ='INSERT INTO house_information(title,house_local,house_info,total_price,single_square) VALUES (%s,%s,%s,%s,%s)'
        for i in range(0, len(item['title'])):
            try:
                # 执行sql语句
                self.cursor.execute(sql, (item['title'][i],
                                          item['house_local'][i],
                                          item['house_info'][i],
                                          item['total_price'][i],
                                          item['single_square'][i]))
                # 提交到数据库执行
                self.db.commit()
                print('成功')
            except Exception as e:
                # 如果发生错误则回滚
                self.db.rollback()
                print(f'失败{e}')
        return item

    def __del__(self):
        self.db.close()
        print('我关闭了')
