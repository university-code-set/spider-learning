"""
Some base class for database connection.
"""
from .proxy import database_configuration_proxy


class BaseConnectionWrapper:
    """
    Its responsibility is wrapping the connection and ensuring the connection is effective.

    And interact with database.
    """
    must_need_options = []

    def __init__(self, configuration: dict):
        self.configuration = configuration
        self.connection = None

    def __getattr__(self, item):
        if self.connection is None:
            self._create_connection()
        return getattr(self.connection, item)

    def _create_connection(self):
        """
        Creating a connection for this database configuration.

        You must rewrite this method in your subclass.
        :return:
        """
        raise NotImplementedError(
            'Please rewriting the <_create_connection> method in the subclass, '
            'because this method is must need.'
        )

    def connection_options(self) -> dict:
        all_options: dict = {}
        for option in self.must_need_options:
            if (value := self.configuration.get(option)) is None:
                raise ConnectionError(
                    'The named <%s> option is must need during connecting the database.' % option
                )
            all_options[option.lower()] = value
        if (options := self.configuration.get('OPTIONS')) is not None:
            all_options.update(options)
        return all_options


class BaseConnectionDispatcher:
    database_proxy_name = None
    connection_wrapper_class = None

    def __init__(self):
        self._configurations = None
        self._connections = {}

    def __getitem__(self, item):
        if self._configurations is None:
            self._load_configurations()
        if not (_configuration := self._configurations.get(item)):
            raise KeyError(
                'The database configuration named <%s> is not found in your database settings, '
                'did you forgot to set it?' % item
            )
        if not (connection := self._connections.get(item)):
            if self.connection_wrapper_class is None:
                raise AttributeError(
                    'The connection wrapper class is not define, '
                    'did you forgot to set it?'
                )
            connection = self.connection_wrapper_class(_configuration)
            self._connections[item] = connection
        return connection

    def _load_configurations(self):
        if self.database_proxy_name is None:
            raise AttributeError(
                'The database proxy name is not define, '
                'did you forgot to set it?'
            )
        self._configurations: dict = getattr(database_configuration_proxy, self.database_proxy_name)


class BaseDefaultConnection:
    def __init__(self, dispatcher, default):
        self._dispatcher = dispatcher
        self._default = default

    def __getattr__(self, item):
        return getattr(self._dispatcher[self._default], item)
