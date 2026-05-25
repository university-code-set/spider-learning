from redis import Redis, ConnectionPool

from fastspider.databases.proxy import REDIS_PROXY_NAME
from fastspider.databases.base import (
    BaseConnectionWrapper,
    BaseDefaultConnection,
    BaseConnectionDispatcher
)


DEFAULT_REDIS_NAME = 'default'


class RedisConnectionWrapper(BaseConnectionWrapper):
    must_need_options = ['DB', 'HOST']

    def _create_connection(self):
        all_options = self.connection_options()
        self.connection = Redis(**all_options)


class RedisConnectionDispatcher(BaseConnectionDispatcher):
    database_proxy_name = REDIS_PROXY_NAME
    connection_wrapper_class = RedisConnectionWrapper


class RedisDefaultConnection(BaseDefaultConnection):
    """
    The redis default connection.
    """


connections = RedisConnectionDispatcher()
connection = RedisDefaultConnection(connections, DEFAULT_REDIS_NAME)
ConnectionPool = ConnectionPool
