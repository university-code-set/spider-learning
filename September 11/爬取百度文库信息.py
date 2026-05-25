from spider import Crawler as c
url = "https://wenku.baidu.com/view/4c2eca9dd35abe23482fb4daa58da0116c171fa2.html?fr=aladdin664466&ind=1"
result = c.requests_function(url)
content_xpath = '<p v-pre class="reader-word-layer reader-word-s1-.*?" style=".*?" >(.*?)</p>'
content = c.re_function(content_xpath, result.text)
for i in content:
    print(f"{i}\n")



