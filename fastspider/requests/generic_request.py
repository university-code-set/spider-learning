from .base import RequestBase


class GenericRequest(RequestBase):
    """
    A generic request class.

    requests = GenericRequest()
    response = requests.get('https://www.domain.com')
    response
    <Response [200]>
    """
    def __init__(self):
        """We don't want you give a parameter for this class."""
        super().__init__()


requests = GenericRequest()
