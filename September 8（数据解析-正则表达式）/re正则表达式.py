import re
import requests
"""
正则表达式中较重要语法
"""
# .
# 用于匹配单个字符，除\n外
# str1 = 'abc d\n'
# print(re.findall("作业", str1))# ['a', 'b', 'c', ' ', 'd']

# \s
# 用于匹配空格字符（空格 换行 返回 制表符）
# str2 = "1 3 4"
# print(re.findall("\s", str2))# [' ', ' ']
#
# # \d
# # 用于匹配十进制数（0-9）
# str3 = "ab3d2b4"
# print(re.findall("\d", str3))# ['3', '2', '4']
#
# # ^
# # 用与判断是否是某字符开头
# # 是则返回开头数据，不是则返回空列表
# # 要放在最前面
# str4 = "python32324"
# print(re.findall("^python", str4))# ['python']
#
# # $
# # 用与判断是否是某字符结尾
# # 是则返回结尾数据，不是则返回空列表
# # 要放在最后面
# str4 = "python32324"
# print(re.findall("4$", str4))# ['4']
#
# # *
# # 代表匹配0-无穷次
# str5 = "11111112 "
# print(re.findall(".*", str5))
#
# # +
# # 代表1次到无穷次
# str5 = "1111 1112"
# print(re.findall(".+", str5))

# match方法
# result = re.match('你好', '你好，世界')
# info = result.group()
# print(info)  # 输出 你好

str_data = '''<div class="imublo clearfix">
    <a href="/caipu/家常菜" target-a="_blank">家常菜</a>
    <a href="/caipu/热菜" target-a="_blank">热菜</a>
    <a href="/caipu/凉菜" target-a="_blank">凉菜</a>
    <a href="/caipu/主食" target-a="_blank">主食</a>
    <a href="/caipu/汤" target-a="_blank">汤</a>
    <a href="/caipu/早餐" target-a="_blank">早餐</a>
    <a href="/caipu/午餐" target-a="_blank">午餐</a>
    <a href="/caipu/海鲜" target="_blank">海鲜</a>
    <a href="/caipu/孕妇" target="_blank">孕妇</a>
    <a href="/caipu/甜品" target="_blank">甜品</a>
    <a href="/caipu/粥" target="_blank">粥</a>
    <a href="/caipu/宝宝食谱" target="_blank">宝宝食谱</a>
    <a href="/caipu/糕点" target="_blank">糕点</a>
    <a href="/caipu/微波炉" target="_blank">微波炉</a>
    <div>这个数据我不需要</div>
</div>'''
# print(re.findall('<a href=".*?" target.*?="_blank">(.*?)</a>', str_data))




