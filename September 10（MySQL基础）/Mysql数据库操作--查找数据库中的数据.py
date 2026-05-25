import pymysql

# 打开数据库连接
db = pymysql.connect(host='localhost',
                     user='root',
                     password='000000',
                     database='Python_Data'
                     )

# 使用cursor()方法获取操作游标
cursor = db.cursor()

# SQL 查询语句
# 星号代表查找符合要求的全部数据
sql = "SELECT * FROM url_data WHERE url_id = 1"

try:
    # 执行SQL语句
    cursor.execute(sql)
    # 获取所有记录列表
    results = cursor.fetchall()
    print(results)
except:
    print("Error: unable to fetch data")

# 关闭数据库
db.close()