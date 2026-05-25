from fastspider.conf import settings


MYSQL_PROXY_NAME = 'mysql'
REDIS_PROXY_NAME = 'redis'


class DatabaseConfigurationProxy:
    """
    A proxy class for all database configurations information.

    You can use the proxy name of database to get it all configurations by this class instance.
    Example:
        database_configuration_proxy = DatabaseConfigurationProxy()
        mysql_configurations = getattr(database_configuration_proxy, MYSQL_PROXY_NAME)
        print(mysql_configurations)
        {'default': {'DATABASE': 'test', 'USER': 'root', 'PASSWORD': '123', 'HOST': '127.0.0.1', 'PORT': '3306'}, ...}

    It's lazy loading for getting configurations.
    """
    def __init__(self):
        self._configurations = {}

    def __getattr__(self, item) -> dict:
        if item not in self._configurations.keys():
            self._load_configurations(item)
        if not (configuration := self._configurations.get(item)):
            raise AttributeError(
                "The database named <%s> configuration was not found in your database configurations, "
                "did you forgot to set it?" % item
            )
        return configuration

    def _load_configurations(self, item):
        database_configuration = settings.DATABASES.get(item)
        self._configurations[item] = database_configuration


database_configuration_proxy = DatabaseConfigurationProxy()
