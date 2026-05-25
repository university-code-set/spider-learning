"""
Some data parser in this module.
"""
from importlib import import_module

from fastspider.tools import module_exists
from fastspider.exceptions import ProjectModuleNotFound


XPATH_MODULE = 'lxml.etree'


def xpath(html: str, _xpath: str):
    """
    A shortcuts of lxml filter:
        response = requests("https://www.example.com")
        title = xpath(response.text, '/html/head/title/text()')
        print(title)
        `The html title`
    :param html: The xml or html string.
    :param _xpath: The XPath.
    :return: The filter result.
    """
    if not module_exists(XPATH_MODULE):
        raise ProjectModuleNotFound(XPATH_MODULE)
    etree = import_module(XPATH_MODULE)
    tree = etree.HTML(html)
    return tree.xpath(_xpath)
