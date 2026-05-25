import csv

# 写入csv时以列表的形式传入，列表里的元素为字典格式
dict1 = [
    {"name": "小明", "age": 18, "sex": "男"},
    {"name": "小花", "age": 18, "sex": "男"},
    {"name": "小光", "age": 18, "sex": "男"}
]
# csv的头部信息以元组的形式传入
header = ("name", "age", "sex")
with open("info.csv", "w+", encoding="utf-8-sig", newline="") as f:
    DictWriter = csv.DictWriter(f, header)
    DictWriter.writeheader()
    DictWriter.writerows(dict1)
