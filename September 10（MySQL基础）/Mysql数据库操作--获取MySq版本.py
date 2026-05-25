'''
首次使用数据库的一些操作:

创建数据库
CREATE DATABASE python_data <==数据库名字;

使用数据库
USE python_data <==数据库名字;

创建数据表
CREATE TABLE movie_data <==数据表名字(
   url_id INT NOT NULL,
   url_title VARCHAR(100) NOT NULL,
   url_author VARCHAR(40) NOT NULL
);

'''

# 导入pymysql
import pymysql

# 打开数据库连接
db = pymysql.connect(host='localhost',
                     user='root',
                     password='000000',
                     database='Python_Data'
                     )

# 使用 cursor() 方法创建一个游标对象 cursor
cursor = db.cursor()

# 使用 execute()  方法执行 SQL 查询
cursor.execute("SELECT VERSION()")

# 使用 fetchone() 方法获取单条数据.
data = cursor.fetchone()

# 使用 cursor() 方法创建一个游标对象 cursor
cursor = db.cursor()

# 使用 execute()  方法执行 SQL 查询
cursor.execute("SELECT VERSION()")

# 使用 fetchone() 方法获取单条数据.
data = cursor.fetchone()

print("Database version : %s " % data)# Database version : 5.7.31

# 关闭数据库连接
db.close()


