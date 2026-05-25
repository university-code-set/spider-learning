import requests
url = "https://img.alicdn.com/imgextra/i4/6000000005141/O1CN011JFZBU1nqcwuM2S4I_!!6000000005141-2-octopus.png"
headers = {
"User-Agent":"Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36"
}
image_name = url.split("/")[-1]
result = requests.get(url, headers=headers)
with open(image_name, "wb") as f:
    f.write(result.content)