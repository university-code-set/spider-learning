"""
Some base configuration information of this project in this file.
"""

# Some mudules or packages that must be installed in this project.
# If current Python environment has not installed all or any,
# it will throw a `ProjectModuleNotFound` error.
# MUST_INSTALL_MUDULES:set = {
#     'requests'
# }

# The base request url, all request will in this url area.
# You can add a necessary sub url by: BASE_URL + '/sub_url'.
BASE_URL: str = 'http://10.3.132.8/jwglxt'

# The request headers.
# Standard: {'Host': 'https://www.example.com';...'}.
# It will attach in every request.
# If it is none, it will generate a random headers.
HEADERS: dict = {}

# If its value is True,
# the project will generate a random user agent and attach in headers.
RANDOM_USER_AGENT: bool = False

# The request cookies.
# Standard: 'JSESSIONID=F855FBF4B945012B1F9942F95A32E5EF; max_age=10'.
# When the project running, it will automatically process this list.
# It will attach in every request.
# COOKIES: str = 'JSESSIONID=FD2CB4D2664B4B58A7945AAEFF7780A2'
COOKIES: str = ''

# If its value is True,
# the `SessionRequest` instance will call the session class so that to set
# an effective session for request instance.
USING_SESSION: bool = True

# Your account username, not essential.
# It will be attached in session class.
USERNAME: str = ''

# Your account password, not essential.
# It will be attached in session class.
PASSWORD: str = ''

# The request timeout, it must be an integer.
# It will attach in every request.
# Its unit is seconds.
TIMEOUT: int = 60 * 20

# All database configurations information. And it's a dict.
# The key is the database type, and the value is the database specific configuration.
# The database type configuration is a dict.
# The key is connection name of this database, the value its specific configuration.
# If you want to add any other configuration for this connection,
# you can add a new field in this connection configuration dict: 'OPTIONS': {'name1' : 'option1'},
# the `OPTIONS` dict key's name must be lowercase.
DATABASES: dict = {
    # 'mysql': {
    #     'default': {
    #         'DATABASE': 'guide_plan',
    #         'USER': 'root',
    #         'PASSWORD': '000000',
    #         'HOST': '127.0.0.1',
    #         'PORT': '3306',
    #     },
    #     'iqiyi': {
    #         'DATABASE': 'iqiyimovie',
    #         'USER': 'root',
    #         'PASSWORD': '000000',
    #         'HOST': '127.0.0.1',
    #         'PORT': '3306',
    #     },
    # },
    'redis': {
        'default': {
            'DB': 0,
            'HOST': '127.0.0.1'  # celery must be `127.0.0.1`, is not `localhost`.
        },
        'log': {
            'DB': 3,
            'HOST': '127.0.0.1'
        },
        'session': {
            'DB': 4,
            'HOST': '127.0.0.1'
        }
    }
}
