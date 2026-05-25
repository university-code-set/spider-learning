import pymysql

# 打开数据库连接
db = pymysql.connect(host='localhost',
                     user='root',
                     password='000000',
                     database='Python_Data'
                     )

# 使用cursor()方法获取操作游标
cursor = db.cursor()

# SQL 插入语句
sql = """INSERT INTO url_data(url_id, url_title, url_author)
         VALUES (1, '第一条数据', '先杀我队友')"""

try:
    # 执行sql语句
    cursor.execute(sql)
    # 提交到数据库执行
    db.commit()
    print('成功')
except:
    # 如果发生错误则回滚
    db.rollback()
    print('失败')

# 关闭数据库连接
db.close()