import os
import re
import base64
from pathlib import Path

import asyncio
import aiohttp
import aiofiles
from Crypto.Cipher import PKCS1_v1_5  # pip install pycryptodome
from Crypto.PublicKey import RSA
from requests.exceptions import JSONDecodeError

from fastspider.databases.redis import connections


# class CustomSession(Session):
#     def get_public_key(self):
#         """
#         Getting RSA public key.
#         :return: The public key of JSON type.
#         """
#         api = self.base_url + '/xtgl/login_getPublicKey.html'
#         public_key = self.requests.get(api).json()
#         return public_key
#
#     def get_en_password(self):
#         """
#         Encrypting the password.
#         :return: The encrypted password.
#         """
#         public_key = self.get_public_key()
#         n, e = (int(base64_coder(value.encode(), is_encode=False, return_string=False).hex(), 16)
#                 for value in public_key.values())
#         rsa_key = RSA.construct((n, e))
#         cipher = PKCS1_v1_5.new(rsa_key)
#         encrypt = base64_coder(cipher.encrypt(self.password.encode()))
#         return encrypt
#
#     def get_csrf_token(self, login_api):
#         """
#         Getting a csrftoken by login page.
#         :param login_api: The login page url.
#         :return: The csrftoken.
#         """
#         html = self.requests.get(login_api).text
#         return re.findall('<input type="hidden" id="csrftoken" name="csrftoken" value="(.*?)"/>', html)[0]
#
#     def set_session(self):
#         login_api = self.base_url + '/xtgl/login_slogin.html'
#         data = {
#             # 'csrftoken': self.get_csrf_token(login_api),
#             'language': 'zh_CN',
#             'yhm': self.username,
#             'mm': self.get_en_password()
#         }
#
#         html = self.requests.post(login_api, data=data).text
#
#         try:
#             content = re.findall('<h3><span>(.*?)</span><a href="#" class="sz" id="wdyy_szbtn"></a></h3>', html)[0]
#             if content == '我的应用':
#                 # print(self.requests.session.cookies)
#                 return True  # successfully set.
#         except IndexError:
#             return None  # failed set.
class SessionManager:
    def __init__(self, username):
        self.username = username
        self._session_cache = connections['session']

    def get(self, port) -> str:
        return self._session_cache.hget(self.username, port).decode()

    def set(self, cookie, port):
        self._session_cache.hset(self.username, port, cookie)

    def all_sessions(self):
        return self._session_cache.hgetall(self.username)

    def has_sessions(self) -> bool:
        return self._session_cache.hlen(self.username) > 0

    def has_session(self, port) -> bool:
        return self._session_cache.hexists(self.username, port)

    def get_random_session(self) -> tuple:
        from random import choice

        port = choice(self._session_cache.hkeys())
        return self.get(port), port

    def close(self):
        self._session_cache.close()


class AsynchronousSession:
    def __init__(self, username, password, base_url, port):
        self.username = username
        self.password = password
        self.base_url = base_url
        self.port = port
        self.session = None

    async def get_public_key(self):
        url = self.base_url + '/xtgl/login_getPublicKey.html'
        async with await self.session.get(url) as response:
            return await response.json()

    async def decrypt_password(self):
        public_key = await self.get_public_key()
        n, e = (int(base64.b64decode(value.encode()).hex(), 16)
                for value in public_key.values())
        rsa_key = RSA.construct((n, e))
        cipher = PKCS1_v1_5.new(rsa_key)
        return base64.b64encode(cipher.encrypt(self.password.encode())).decode()

    async def set_session(self):
        # 默认ClientSession使用的是严格模式的 aiohttp.CookieJar. RFC 2109，
        # 明确的禁止接受url和ip地址产生的cookie，只能接受 DNS 解析IP产生的cookie。
        # 可以通过设置aiohttp.CookieJar 的 unsafe=True 来配置
        cookie_jar = aiohttp.CookieJar(unsafe=True)
        timeout = aiohttp.ClientTimeout(total=60*20)
        async with aiohttp.ClientSession(cookie_jar=cookie_jar, timeout=timeout) as self.session:
            encrypt_password = await self.decrypt_password()
            url = self.base_url + '/xtgl/login_slogin.html'
            data = {
                'language': 'zh_CN',
                'yhm': self.username,
                'mm': encrypt_password
            }
            async with await self.session.post(url, data=data) as response:
                if str(response.url) != url:  # 登录成功重定向后url改变
                    cookies = self.session.cookie_jar.filter_cookies(url)
                    return cookies.get('JSESSIONID').value, self.port
                else:
                    return None


async def async_set_session(username, password):
    manager = SessionManager(username)
    sessions = [AsynchronousSession(username, password, 'http://10.3.132.%s/jwglxt' % port, port)
                for port in range(5, 10)]
    tasks = [asyncio.create_task(session.set_session()) for session in sessions]
    cookies_info = await asyncio.gather(*tasks, return_exceptions=True)
    for cookie_info in cookies_info:
        if isinstance(cookie_info, tuple):
            cookie, port = cookie_info
            manager.set(cookie, port)
        elif isinstance(cookie_info, asyncio.TimeoutError):
            print(cookie_info, '超时')
    manager.close()


def set_session(username, password):
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(async_set_session(username, password))


class ParseStudentID:
    def __init__(self, student_id: str) -> None:
        self.student_id = student_id
        self.groups = re.match(r'(\d\d)(\d\d)(\d)(\d\d)(\d)\d*', student_id).groups()

    @property
    def grade(self):
        """学生年级"""
        return self.groups[0]

    @property
    def year(self):
        return '20' + self.grade

    @property
    def major_id(self):
        """专业ID"""
        return self.groups[1] + self.groups[3]

    @property
    def student_class(self):
        """学生班级"""
        return self.grade + self.groups[-1]

    @property
    def class_id(self):
        """班级ID"""
        return self.major_id + self.student_class

    @property
    def student_mark(self):
        """学生标记"""
        return self.groups[2]


class RunningLogs:
    def __init__(self, key):
        self._connection = connections['log']
        self._key = key
        self.messages = {
            'step-1_kch_id': {
                1: '课程ID设置成功',
                0: '课程ID设置失败'
            },
            'step-3_jxb_ids': {
                1: '教学班ID设置成功',
                0: '教学班ID设置失败'
            },
            'step-2_xkkz_id': {
                1: 'xkkz_id设置成功',
                0: 'xkkz_id设置失败'
            },
        }

    def set(self, name, success):
        self._connection.hset(self._key, name, self.messages[name][success])

    def set_others(self, name, message):
        self._connection.hset(self._key, name, message)


class CourseSelector:
    # 开课类型代码，公选课 10，体育课 05，主修课程 01（英语、思政类），特殊课程 09，其他特殊课程 11
    course_type: str = ''
    term: int = 12  # 上学期 3，下学期 12
    select_course_year: int = 2023  # 选课学年码

    def __init__(self, filter_condition, username, cookie_string, port):
        self.filter_condition = filter_condition  # 过滤条件
        self.username = username  # 学号
        self.kch_id = None  # 课程ID
        self.jxb_ids = None  # 教学班ids
        self.xkkz_id = None
        self.parser = ParseStudentID(username)  # 解析学号
        self.base_dir = Path(__file__).resolve().parent
        # 获取教学班ids所需的表单数据
        self.get_jxb_ids_data = {
            'bklx_id': 0,  # 补考类型id
            'xqh_id': 3,  # 校区号id
            'jg_id': '206',  # 学院id
            'zyfx_id': 'wfx',  # 专业方向 无方向
            'njdm_id': self.parser.year,  # 年级ID，必须  2022
            'bh_id': self.parser.class_id,  # 班级ID  0425221
            'xbm': 3,  # 学班名
            'xslbdm': 'wlb',  # 学生类别代码 无类别
            'mzm': 13,  #
            'xz': 4,  # 学制
            'ccdm': 3,  # 层次代码
            'xsbj': self.parser.student_mark,  # 学生标记
            'xkxnm': self.select_course_year,  # 选课学年码
            'xkxqm': self.term,  # 选课学期码（上下学期，上学期3，下学期12）
            'filter_list[0]': self.filter_condition,  # 过滤条件
            'kklxdm': '',  # 开课类型代码，公选课10，体育课05、主修课程01，特殊课程09
            'kch_id': '',  # 课程id
            'xkkz_id': ''  # 选课的时间，课程的类型（主修、体育、特殊、通识）
        }
        # 选课api所需的表单数据
        self.select_course_data = {
            'jxb_ids': '',
            'kch_id': '',
            'qz': 0  # 权重
        }
        self.log = RunningLogs(f'{username}-{filter_condition}')
        self.cookies = {'JSESSIONID': cookie_string}
        self.session = None

        base_url = 'http://10.3.132.%s/jwglxt' % port  # 请求基础路径
        self.select_course_api = base_url + '/xsxk/zzxkyzbjk_xkBcZyZzxkYzb.html?gnmkdm=N253512'  # 选课api
        self.index_url = base_url + '/xsxk/zzxkyzb_cxZzxkYzbIndex.html?gnmkdm=N253512&layout=default'  # 选课首页
        self.jxb_ids_api = base_url + '/xsxk/zzxkyzbjk_cxJxbWithKchZzxkYzb.html?gnmkdm=N253512'  # 获取教学班ids的api
        self.base_url = base_url

    async def set_kch_id(self):
        raise NotImplementedError('重写该方法')

    async def set_xkkz_id(self):
        raise NotImplementedError('重写该方法')

    async def set_jxb_ids(self):
        self.get_jxb_ids_data['xkkz_id'] = self.xkkz_id
        self.get_jxb_ids_data['kch_id'] = self.kch_id
        self.get_jxb_ids_data['kklxdm'] = self.course_type
        response = await self.session.post(self.jxb_ids_api, data=self.get_jxb_ids_data)
        json_data = await response.json()
        try:
            self.jxb_ids = json_data[0]['do_jxb_id']
        except JSONDecodeError:
            return
        except TypeError:
            self.log.set_others('step-3_error_in_set_jxb_ids', '非法请求')
            return

    async def prepare_for_selecting(self):
        await self.set_kch_id()
        if self.kch_id is None:
            self.log.set('step-1_kch_id', 0)
            return 1
        self.log.set('step-1_kch_id', 1)

        await self.set_xkkz_id()
        if self.xkkz_id is None:
            self.log.set('step-2_xkkz_id', 0)
            return 1
        self.log.set('step-2_xkkz_id', 1)

        await self.set_jxb_ids()
        if self.jxb_ids is None:
            self.log.set('step-3_jxb_ids', 0)
            return 1
        self.log.set('step-3_jxb_ids', 1)

    async def async_select(self):
        timeout = aiohttp.ClientTimeout(total=60*20)
        self.session = aiohttp.ClientSession(cookies=self.cookies, timeout=timeout)
        res = await self.prepare_for_selecting()
        if res:
            await self.session.close()
            return 0
        self.select_course_data['kch_id'] = self.kch_id
        self.select_course_data['jxb_ids'] = self.jxb_ids
        response = await self.session.post(self.select_course_api, data=self.select_course_data)
        try:
            json_data = await response.json()
            if json_data['flag'] == '1':
                self.log.set_others('step-4', '选课成功')
                return 1
            else:
                self.log.set_others('step-4_server_response', json_data['msg'])
                return 0
        except JSONDecodeError:
            self.log.set_others('step-4_json_decode_error_in_select', '选课异常')
            return 0
        finally:
            response.close()
            await self.session.close()

    def select(self):
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        return loop.run_until_complete(self.async_select())


class PublicChoiceCourseSelector(CourseSelector):
    course_type = '10'  # 公选课

    async def set_kch_id(self):
        async with aiofiles.open(os.path.join(self.base_dir, 'public-course_info.txt'), 'r', encoding='utf8') as f:
            course_info = eval(await f.read())
            kch = course_info.get(self.filter_condition)
            self.kch_id = kch.get('id')
            self.log.set_others('step-0_found_course', kch.get('name'))

    async def set_xkkz_id(self):
        async with await self.session.get(self.index_url) as response:
            html = await response.text()
        try:
            self.xkkz_id = re.findall('<input type="hidden" name="firstXkkzId" id="firstXkkzId" value="(.*?)"/>',
                                      html)[0]
        except IndexError:
            return None


class PhysicalEducationCourseSelector(CourseSelector):
    course_type = '05'  # 体育课

    async def set_kch_id(self):
        async with aiofiles.open(os.path.join(self.base_dir, 'PE-course_info.txt'), 'r', encoding='utf8') as f:
            course_info: dict = eval(await f.read())
        for name, course_id in course_info.items():
            if self.filter_condition in name:
                self.kch_id = course_id
                self.log.set_others('step-0_found_course', name)
                return

    async def set_xkkz_id(self):
        response = await self.session.get(self.index_url)
        html = await response.text()
        regex = re.compile(r"""<a id="tab_kklx_\d\d".*?"queryCourse\(.*?,'05','(.*?)','.*?','.*?'\)".*?>体育分项</a>""",
                           re.S)
        try:
            groups = regex.search(html).groups()
        except AttributeError:
            self.xkkz_id = None
        else:
            if groups:
                self.xkkz_id = groups[0]
            else:
                self.log.set_others('step-2_error_in_set_xkkz_id', 'xkkz_id获取失败，可能不在选课时间内。')


class EnglishCourseSelector(CourseSelector):
    course_type = '01'  # 主修课程

    def __init__(self, filter_condition: str, username: str, cookie_string, port, section='星期一第1-2'):
        """
        :param filter_condition: 查询条件
        :param username: 学号
        :param section: 第几节英语课
        """
        super().__init__(filter_condition, username, cookie_string, port)
        self.search_course_api = self.base_url + '/xsxk/zzxkyzb_cxZzxkYzbPartDisplay.html?gnmkdm=N253512'
        self.section = section

    async def search_course(self):
        data = self.get_jxb_ids_data.copy()
        data['kspage'] = 1
        data['jspage'] = 10
        data['kklxdm'] = '01'
        async with await self.session.post(self.search_course_api, data=data) as response:
            for json_data in response.json()['tmpList']:
                print(json_data)

    def set_kch_id(self):
        self.kch_id = 'E0C14E34FA15301BE0530284030AC4CF'

    def set_xkkz_id(self):
        self.xkkz_id = '0DED336E5061CC2AE0630284030A0FB8'
