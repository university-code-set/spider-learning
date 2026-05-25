import execjs


# 先读取js文件
f = open('sum.js', 'r', encoding='utf-8')
js_data = f.read()
f.close()
# 编码js文件
js_code = execjs.compile(js_data)
# 调用js里的函数并传值
return_data = js_code.call('exports', '西瓜')  # 调用c这个函数，传入1和1这两个参数
print(return_data)

