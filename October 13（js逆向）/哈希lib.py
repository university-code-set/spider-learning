import hashlib

# md5会将一条数据转换成一个32位的字符串
m = hashlib.md5()
m.update('abasdf'.encode('utf-8'))
print(m.hexdigest())
