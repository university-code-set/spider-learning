from spider import Crawler as c
url = "https://webfs.ali.kugou.com/202209121302/91323e63edd7cb8153f0fe320387fefb/KGTX/CLTX001/05c9b451349872c078d6243f9837364d.mp3"
result = c.requests_function(url)
f = open("111.mp3", "wb")
f.write(result.content)
f.close()





