from .base import SessionRequestBase


class SessionRequest(SessionRequestBase):
    """
    A session request class.
    It will save a same session for http request.
    But the session is null.
    If the settings.USING_SESSION is true,
    usage:
        1.
            requests = SessionRequest(SessionClass)
        2.
            requests = SessionRequest()
            requests.session_class = SessionClass
        It will call your session class and keep session from begin to end.
        The session class detail requirements you can refer to `fastspider.base.SessionBase`.
    """


requests = SessionRequest()
