import requests
import json
from spider.spider import rand_headers

true = True
false = False
null = None
undefined = None
url = 'https://vd6.l.qq.com/proxyhttp'

headers = {
    'Cookie': 'ptui_loginuin=1834763300; RK=yuVR8YMRNq; ptcz=2aab7714a73e1f09f162183e3f322991771ce7f50554b2708fc153fb96afdccc; pgv_pvid=9546585377; tvfe_boss_uuid=e6a5bc8c6d1e4033; o_cookie=1834763300; appuser=F8501292BE81409D; o_minduid=6i4dX6bnlZgbThuMQYkdfLCicimKkR-F; eas_sid=h1u6M7W1W0v7f8b0f950f6K406; LCZCturn=142; LZCturn=408; LBSturn=744; LPCZCturn=893; Lturn=850; LKBturn=559; pgv_info=ssid=s7554914048; vversion_name=8.2.95; video_omgid=0eb8ea4963b2feee; LPDFturn=180; LPPBturn=210; LPVLturn=119; LPLFturn=332; LPSJturn=688; LVINturn=266; LPHLSturn=45; LDERturn=373'
}
headers.update(rand_headers())
data = {
    'adparam': "pf=in&pf_ex=pc&pu=0&pt=0&platform=10201&from=0&flowid=c14d23eb9e19ecc03814aa66851999b6&guid=0eb8ea4963b2feee&coverid=mzc00200sq4adbj&vid=d0044so2bs0&chid=0&tpid=1&refer=https%3A%2F%2Fv.qq.com%2Fchannel%2Fmovie%2Flist%3Ffilter_params%3Dsort%253D75%26page_id%3Dchannel_list_second_page&url=https%3A%2F%2Fv.qq.com%2Fx%2Fcover%2Fmzc00200sq4adbj%2Fd0044so2bs0.html&lt=qq&opid=860006FD3AF00E04B73839E03CD71128&atkn=76FEB71BF6BF04D230C2DD4564F6F67D&appid=101483052&uid=593555791&tkn=cxAiCecB_9T-sDyl96eetQ.N&rfid=5abd24813c590ec5b78be677d4fe0482_1671772163&v=1.13.15&vptag=www_baidu_com%7Cchannel&ad_type=LD%7CKB%7CPVL&live=0&appversion=3.2.29&ty=web&adaptor=1&dtype=1&resp_type=json&s_img=webp",
    'buid': "vinfoad",
    'sspAdParam': '{"ad_scene":1,"pre_ad_params":{"ad_scene":1,"user_type":0,"video":{"base":{"vid":"d0044so2bs0","cid":"mzc00200sq4adbj"},"is_live":false,"type_id":1,"referer":"https://v.qq.com/channel/movie/list?filter_params=sort%3D75&page_id=channel_list_second_page","url":"https://v.qq.com/x/cover/mzc00200sq4adbj/d0044so2bs0.html","flow_id":"c14d23eb9e19ecc03814aa66851999b6","refresh_id":"5abd24813c590ec5b78be677d4fe0482_1671772163"},"platform":{"guid":"0eb8ea4963b2feee","channel_id":0,"site":"web","platform":"in","from":0,"device":"pc","play_platform":10201,"pv_tag":"www_baidu_com|channel"},"player":{"version":"1.13.15","plugin":"1.15.22","switch":1,"play_type":"0","img_type":"webp"},"token":{"type":1,"vuid":593555791,"vuser_session":"cxAiCecB_9T-sDyl96eetQ.N","app_id":"101483052","open_id":"860006FD3AF00E04B73839E03CD71128","access_token":"76FEB71BF6BF04D230C2DD4564F6F67D"}}}',
    'vinfoparam': "charge=0&otype=ojson&defnpayver=3&spau=1&spaudio=0&spwm=1&sphls=2&host=v.qq.com&refer=https%3A%2F%2Fv.qq.com%2Fx%2Fcover%2Fmzc00200sq4adbj%2Fd0044so2bs0.html&ehost=https%3A%2F%2Fv.qq.com%2Fx%2Fcover%2Fmzc00200sq4adbj%2Fd0044so2bs0.html&sphttps=1&encryptVer=8.1&cKey=7175FB98845F13C08E618BE13A1E5A211940A6F05714C809D921B88D0BBE41D141F4EB21F54547FA7898125A69951E3AA4737321B726F38B9E2896FE48A2CBF1C2F2D38DBBB0DA3164F2900A39DF3E8117AB907C81DAF0587AFFEF55AF588346F8C5CA77DFAEE6AF3CE810DA59F1DC13EFB89863887400DD86754C60FB6EE726F564C784036739824EAA8CEC8847A56FE7FBB2DAECF7BE71191669CAF1159B7493CDB35081890215C37B27952AC8F60B33CE118C1E29652BFA9EC57560688C3B6784F10CC7A9B751E1512D5D54EA6E66D043D4EEAD8189D4AAFD1AFCBB10053D29658798FC686E14804CB9FBCB3D170BE775842CFA088D830C193961CDBCB618&clip=4&guid=0eb8ea4963b2feee&flowid=c14d23eb9e19ecc03814aa66851999b6&platform=10201&sdtfrom=v1010&appVer=3.5.57&unid=&auth_from=&auth_ext=&vid=d0044so2bs0&defn=fhd&fhdswitch=0&dtype=3&spsrt=2&tm=1671776791&lang_code=0&logintoken=%7B%22access_token%22%3A%2276FEB71BF6BF04D230C2DD4564F6F67D%22%2C%22appid%22%3A%22101483052%22%2C%22vusession%22%3A%22cxAiCecB_9T-sDyl96eetQ.N%22%2C%22openid%22%3A%22860006FD3AF00E04B73839E03CD71128%22%2C%22vuserid%22%3A%22593555791%22%2C%22video_guid%22%3A%220eb8ea4963b2feee%22%2C%22main_login%22%3A%22qq%22%7D&spvvpay=1&spadseg=3&spav1=15&spsfrhdr=0&spvideo=0&spm3u8tag=67&spmasterm3u8=3&drm=8"
}
response = requests.post(url, headers=headers, data=json.dumps(data))
json_data = eval(response.json()['vinfo'])
print(1)
video_url = json_data['vl']['vi'][0]['ul']['ui'][3]['url']
# m3u8链接
m3u8_url = "/".join(video_url.split('/')[:-1])
video_response = requests.get(video_url, headers=headers)
video_url_list = []
for i in video_response.text.splitlines():
    if '?' in i:
        video_url_list.append(f'{m3u8_url}/{i}')
flag = 1
for j in video_url_list:
    video_response = requests.get(j)
    with open('video.mp4', 'ab') as f:
        f.write(video_response.content)
        print(f"第{flag}/{len(video_url_list)}个小视频下载成功")
        flag += 1
