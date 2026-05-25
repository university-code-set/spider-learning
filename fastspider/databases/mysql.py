"""
This module wrapped the mysql connection,
and provided a convenient management for all mysql connections.

connection: The default mysql connection.

connections: It contains all mysql connections.
You can switch the mysql connection by:
    db1_conn = connections['db1']
    db2_conn = connections['db2']

You can use them like `pymysql_connection = pymysql.connect()`.
So, `pymysql_connection.cursor()` and `connection.cursor()` are equal.
"""
from importlib import import_module

from fastspider.exceptions import ProjectModuleNotFound
from fastspider.tools import module_exists
from fastspider.databases.base import (
    BaseConnectionWrapper,
    BaseDefaultConnection,
    BaseConnectionDispatcher
)
from fastspider.databases.proxy import MYSQL_PROXY_NAME


MYSQL_MODULE_NAME = 'MySQLdb'
DEFAULT_MYSQL_NAME = 'default'


def import_mysql_module():
    """
    import the mysql module.
    :return: mysql module
    """
    if not module_exists(MYSQL_MODULE_NAME):
        if not module_exists('pymysql'):
            raise ProjectModuleNotFound('mysqlclient')
        pymysql = import_module('pymysql')
        pymysql.install_as_MySQLdb()
    return import_module(MYSQL_MODULE_NAME)


class MysqlConnectionWrapper(BaseConnectionWrapper):
    must_need_options = ['USER', 'DATABASE', 'PASSWORD', 'HOST', 'PORT']

    def _create_connection(self):
        all_options = self.connection_options()
        all_options['port'] = int(all_options['port'])
        mysql_module = import_mysql_module()
        self.connection = mysql_module.connect(**all_options)


class MysqlConnectionDispatcher(BaseConnectionDispatcher):
    database_proxy_name = MYSQL_PROXY_NAME
    connection_wrapper_class = MysqlConnectionWrapper



class MysqlDefaultConnection(BaseDefaultConnection):
    """
    The mysql default connection.
    """


connections = MysqlConnectionDispatcher()
connection = MysqlDefaultConnection(connections, DEFAULT_MYSQL_NAME)
