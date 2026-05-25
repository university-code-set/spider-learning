from requests import request

from Reptile.MetaSession import MetaSession
from Reptile.head_format import head_format


class Requests:
    """用类封装了requests的函数功能"""
    @classmethod
    def get(cls, url=None,
            headers=None, files=None,
            data=None, params=None,
            auth=None, cookies=None,
            hooks=None, json=None):
        """request的get请求"""
        data, params, headers = cls._data_conversion(data, params, headers)
        return cls._request('GET', url, headers,
                            files, data, params,
                            auth, cookies, hooks,
                            json)

    @classmethod
    def post(cls, url=None,
             headers=None, files=None,
             data=None, params=None,
             auth=None, cookies=None,
             hooks=None, json=None):
        """request的post请求"""
        data, params, headers = cls._data_conversion(data, params, headers)
        return cls._request('POST',
                            url, headers,
                            files, data, params,
                            auth, cookies, hooks,
                            json)

    @staticmethod
    def _request(method, url, headers, files, data, params, auth, cookies, hooks, json):
        """request数据格式转换与数据移交"""

        # 调用requests的接口使用 并且返回响应对象
        return request(method, url, headers=headers,
                       files=files, data=data,
                       params=params, auth=auth,
                       cookies=cookies, hooks=hooks,
                       json=json)

    @classmethod
    def session_get(cls, url=None,
                    headers=None, files=None,
                    data=None, params=None,
                    auth=None, cookies=None,
                    hooks=None, json=None):
        """session的get请求"""
        my_session = MetaSession()
        data, params, headers = cls._data_conversion(data, params, headers)
        return my_session.meta_session('GET', url, headers=headers,
                                       files=files, data=data, params=params,
                                       auth=auth, cookies=cookies, hooks=hooks,
                                       json=json)

    @classmethod
    def session_post(cls, url=None,
                     headers=None, files=None,
                     data=None, params=None,
                     auth=None, cookies=None,
                     hooks=None, json=None):
        """session的post请求"""
        my_session = MetaSession()
        data, params, headers = cls._data_conversion(data, params, headers)
        return my_session.meta_session('POST', url, headers=headers,
                                       files=files, data=data, params=params,
                                       auth=auth, cookies=cookies, hooks=hooks,
                                       json=json)

    @staticmethod
    def _data_conversion(data, params, headers):
        head = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
        }
        headers = head if headers is None else headers
        # 自动识别对象
        if isinstance(data, str):
            data = head_format(data)

        if isinstance(params, str):
            params = head_format(params)

        if isinstance(headers, str):
            headers = head_format(headers)
        return data, params, headers


if __name__ == '__main__':
    req = Requests.get('https://www.meishij.net/chufang/diy/jiangchangcaipu/?&page=0')
    print(req.text)
