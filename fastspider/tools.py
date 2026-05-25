"""
Function wrap of spider.
"""
import re
import hashlib
import base64

from fastspider.conf import settings
from fastspider.exceptions import ProjectModuleNotFound


def convert_text_string_to_dict(text_string: str) -> dict:
    """
    :param text_string: Will be formatted.
    :return: The result of formatted data.
    Example:
        text_string = '''
            Cookie: ...,
            User-Agent: ...,
            ...
        '''
        convert_text_string_to_dict(text_string)
        {'Cookie': '...', 'User-Agent': '...'}
    """
    result = {}  # save the result
    lines = text_string[1: -1].splitlines()
    for line in lines:
        line = line.strip()
        if line != '':
            name, value = re.findall("(.*): (.*)", line)[0]
            if name[0] == ':':
                name = name[1:]
            result[name] = value
    return result


def random_user_agent() -> dict:
    """
    Random generate a fake user agent.

    You need install a rely on `fake_useragent` before using this function.
    Executing the command of `pip install fake_useragent` in your Python environment.

    Example:
        headers = {'Cookie': '...'}
        headers.update(rand_user_agent())
        headers
        {'Cookie': '...', 'User-Agent': 'Mozilla/5.0...'}
    """
    from fake_useragent import FakeUserAgent

    agent = FakeUserAgent()
    return {'User-Agent': agent.random}


def md5(string: str) -> str:
    """
    A shortcuts of md5 code.
    :param string:
    :return:
    """
    if isinstance(string, str):
        hasher_md5 = hashlib.md5()
        hasher_md5.update(string.encode())
        return hasher_md5.hexdigest()
    return ''


def _get_convert_function(is_encode):
    return base64.b64encode if is_encode else base64.b64decode


def base64_coder(
    string,
    is_encode: bool = True,
    return_string: bool = True
) -> str or bytes:
    """
    Providing a shortcuts of converting between string and base64.
    :param string: The object to be converted.
    :param return_string: If is_string is True, the return type will is a str object, else is bytes object.
    :param is_encode: If it's True, the function will return an encoding result, otherwise return a decoding result.
    :return: The coded result.
    """
    convertor = _get_convert_function(is_encode)
    if isinstance(string, str):
        encode_result = convertor(string.encode())
    elif isinstance(string, bytes):
        encode_result = convertor(string)
    else:
        encode_result = b''
    return encode_result.decode() if return_string else encode_result


def module_exists(module_name: str) -> bool:
    """
    Checking the module exists or not in current Python environment.
    :param module_name: The module name.
    :return: If the module exists, return True, else return False.
    """
    from importlib import util

    spec = util.find_spec(module_name)
    return False if spec is None else True


def checking_modules() -> None:
    """
    Checking all must need to install modules.
    :return:
    """
    for module_name in settings.MUST_INSTALL_MUDULES:
        if not module_exists(module_name):
            raise ProjectModuleNotFound(module_name)


def parse_cookies(cookies: str) -> dict:
    """
    cookies = 'JSESSIONID=F855FBF4B945012B1F9942F95A32E5EF; max_age=10'
    cookies = get_cookies(cookies)
    {'JSESSIONID': 'F855FBF4B945012B1F9942F95A32E5EF', 'max_age': '10'}
    :param cookies:
    :return:
    """
    dict_cookies = {}
    for cookie in cookies.split(';'):
        if cookie:
            if cookie[0] == ' ':
                cookie = cookie[1:]
            content = cookie.split('=', 1)
            dict_cookies[content[0]] = content[1]
    return dict_cookies
