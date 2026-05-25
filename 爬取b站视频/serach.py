import requests
from single import Single


class Search(Single):
    def __init__(self, keyword):
        self.url = f'https://search.bilibili.com/video?keyword=python'
        super().__init__()

    def execute(self):
        response = requests.get(self.url, headers=self.headers)
        print(response.text)


# a = Search("python")
# a.execute()