"""
Some interfaces of this project to start.
"""
from datetime import datetime

# from requests.exceptions import JSONDecodeError
from tasks import (
    physical_education_task,
    public_choice_task
)


BEGINNING_TIME = datetime(2024, 1, 12, 9, 39, 20)
beginning_time = datetime.utcfromtimestamp(BEGINNING_TIME.timestamp())


def physical_education_course(conditions: list, username: str, password: str):
    """体育课选选课API"""
    physical_education_task.apply_async(args=(conditions, username, password), eta=beginning_time)


def public_choice_course(conditions: list, username: str, password: str):
    """公选课选课API"""
    public_choice_task.apply_async(args=(conditions, username, password), eta=beginning_time)


# def update_course_info():
#     import requests
#
#     url = 'http://10.3.132.8/jwglxt/xsxk/zzxkyzb_cxZzxkYzbPartDisplay.html?gnmkdm=N253512'
#
#     data = {
#         'bklx_id': 0,  # 补考类型id
#         'kch_id': '',  # 课程id
#         'xkkz_id': '',  # 选课的时间，课程的类型（主修、体育、特殊、通识）
#         'filter_list[0]': '',
#         'xkxnm': 2023,  # 2023学年
#         'xkxqm': 12,  # 下学期
#         'kklxdm': '01',  # 开课类型代码
#         'kspage': 1,  # kspage: 1，后来的值：jspage + 1
#         'jspage': 10,  # jspage: 10，后来每次 + 10
#         'zyfx_id': 'wfx',
#         'bh_id': '0425221',  # 班级ID
#         'xbm': 1,  # 学班名
#         'xslbdm': 'wlb',
#         'mzm': '13',
#         'xz': 4,
#         'ccdm': 300,
#         'xsbj': 4,  # 学生标记
#         'xqh_id': 3,  # 校区号
#         'jg_id': '206',  # 学院id
#         'njdm_id': '2022'  # 貌似跟当前学号没有关系，表示当前年级开课情况（体育课）
#     }
#
#     headers = {
#         'Cookie': 'JSESSIONID=EDD3B4258518ED30C2B4B97BAF4A8EFD'
#     }
#     # f = open('-course_info.txt', 'w', encoding='utf-8')
#     # content:dict = {}
#
#     while True:
#         response = requests.post(url, data=data, headers=headers)
#
#         try:
#             json_data_list = response.json()
#         except JSONDecodeError:
#             print(response.text)
#             return
#
#         if not (temp_list := json_data_list['tmpList']):
#             break
#
#         for json_data in temp_list:
#             print(json_data)
#             # content[json_data['kcmc']] = json_data['kch']
#             # kch = json_data['kch']
#             # if content.get(kch):
#             #     continue
#             # else:
#             #     value = {'name': json_data['kcmc'], 'id': json_data['kch_id']}
#             #     content[kch] = value
#             #     print(value)
#         # 翻页
#         data['kspage'] = int(data['jspage']) + 1
#         data['jspage'] = int(data['jspage']) + 10
#
#     # f.write(str(content))
#     # f.close()
#
#
# if __name__ == '__main__':
#     select_physical_education_course(['珍珠'], '2204425143', '')
