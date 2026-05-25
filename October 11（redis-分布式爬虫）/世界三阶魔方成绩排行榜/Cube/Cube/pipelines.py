# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

import pymysql
class CubePipeline:
    def __init__(self):
        self.db = pymysql.connect(
            host='localhost',
            user='root',
            password='000000',
            database='cube_result'
        )
        self.cursor = self.db.cursor()
    def process_item(self, item, spider):
        sql = 'INSERT INTO rubiks_cube_result(name,region,result,competition_local,competition_time) VALUES (%s,%s,%s,%s,%s)'
        for i in range(0, len(item['name'])):
            try:
                self.cursor.execute(sql,(
                    item['name'][i],
                    item['region'][i],
                    item['result'][i],
                    item['competition_local'][i],
                    item['competition_time'][i]))
                self.db.commit()
                print("插入数据成功")
            except Exception as e:
                self.db.rollback()
                print(f"插入数据失败:{e}")
        return item
    def __del__(self):
        self.db.close()

