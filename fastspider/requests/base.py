"""
Some base classes of this project.
"""
import requests

from fastspider.conf import settings
from fastspider.exceptions import (
    SessionSetFailed,
)
from fastspider.tools import (
    parse_cookies,
    random_user_agent
)


USER_AGENT_NAME = 'User-Agent'


class _HTTPBase:
    """
    A http base class of this project.
    In this project, all most were created classes will inherit this base class.
    """
    def __new__(cls, *args, **kwargs):
        """Attaching some attributes for instance."""
        _instance = super(_HTTPBase, cls).__new__(cls)
        _instance.timeout = settings.TIMEOUT
        _instance.base_url = settings.BASE_URL
        _instance.cookies = parse_cookies(settings.COOKIES)
        headers: dict = settings.HEADERS
        if settings.RANDOM_USER_AGENT and USER_AGENT_NAME not in headers.keys():
            headers.update(random_user_agent())
        _instance.headers = headers
        return _instance


class SessionBase(_HTTPBase):
    """
    Setting an effective session for an instance of Request.
    """
    username = None
    password = None

    def __init__(self, request_instance):
        """
        Setting an instance attribute of `RequestBase` or its subclass for this class.
        :param request_instance: The instance of `RequestBase` or its subclass.
        """
        # print('Simulating login...')
        self.requests = request_instance
        # self.username = settings.USERNAME
        # self.password = settings.PASSWORD

    def set_session(self, *args, **kwargs):
        """
        Setting your session for requests object here.
        Your `set_session` method should return a True.
        :return:
        """
        raise NotImplementedError('The set_session method has not define. Please override the set_session method.')


class RequestBase(_HTTPBase):
    """
    The request base class, it wrapp up some request methods for http request.
    """
    def __init__(self, _session=None):
        self.session = _session if _session is not None else requests

    def get(self, url, headers=None, params=None, **kwargs):
        if headers is None:
            headers = self.headers
        # kwargs.setdefault('cookies', self.cookies)
        return self.session.get(
            url,
            params=params,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )

    def post(self, url, headers=None, data=None, json=None, **kwargs):
        if headers is None:
            headers = self.headers
        # kwargs.setdefault('cookies', self.cookies)
        return self.session.post(
            url,
            data=data,
            json=json,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )

    def patch(self, url, headers=None, data=None, **kwargs):
        if headers is None:
            headers = self.headers
        # kwargs.setdefault('cookies', self.cookies)
        return self.session.patch(
            url,
            data=data,
            headers=headers,
            timeout=self.timeout,
            **kwargs
        )

    def put(self, url, headers=None, data=None, **kwargs):
        if headers is None:
            headers = self.headers
        # kwargs.setdefault('cookies', self.cookies)
        return self.session.put(
            url,
            headers=headers,
            data=data,
            timeout=self.timeout,
            **kwargs
        )

    def delete(self, url, headers=None, data=None, **kwargs):
        if headers is None:
            headers = self.headers
        # kwargs.setdefault('cookies', self.cookies)
        return self.session.delete(
            url,
            headers=headers,
            data=data,
            timeout=self.timeout,
            **kwargs
        )


class SessionRequestBase(RequestBase):
    """
    The request base class.
    It will make sure every request has a same session.
    """
    def __init__(self, session_class=None):
        """
        When you will use the session,
        it will call the _process_request method.

        The process_request method will call your session class,
        so that to make the instance have an effective session.
        """
        super().__init__(requests.Session())
        if session_class is not None and settings.USING_SESSION:
            self._session_class = session_class
            self._process_request()

    def _process_request(self):
        """
        The set_session method of session_class must return a True.
        :return:
        """
        session_object = self._session_class(self)
        response = session_object.set_session()
        if not response:
            raise SessionSetFailed()

    @property
    def session_class(self):
        return self._session_class

    @session_class.setter
    def session_class(self, session_class):
        if session_class is not None and settings.USING_SESSION:
            self._session_class = session_class
            self._process_request()


class SingletonMetaClass(type):
    """
    Singleton pattern: It ensures the class has only one instance.
    """
    def __call__(cls, *args, **kwargs):
        if not hasattr(cls, 'instance'):
            cls.instance = super().__call__(*args, **kwargs)
        return cls.instance
