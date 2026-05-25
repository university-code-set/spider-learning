"""
Some may using exceptions in this project.
"""


class DoseNotExist(Exception):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return 'The %s DoseNotExist during processing request.' % self.name


class SessionException(Exception):
    pass


class SessionInvalid(SessionException):
    def __init__(self, resource):
        self.resource = resource

    def __str__(self):
        return 'The %s get failed, may be your session is invalid. ' \
               'Please replacing an effective session and again to launch a new request.' % self.resource


class SessionClassNotFound(SessionException):
    def __str__(self):
        return "The session class is not found in your `Request` class, " \
               "did you forgot to set a session class?"


class SessionSetFailed(SessionException):
    def __str__(self):
        return 'The session set failed when attempting to set, please checking your `set_session` method.'


class NoneCookieError(Exception):
    def __str__(self):
        return 'The session is None, did you forgot to set an effective session in Cookie?'


class ProjectModuleNotFound(ModuleNotFoundError):
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return 'The <%s> module or package is not found in this Python environment, ' \
               'did you forgot to install it?' % self.name
