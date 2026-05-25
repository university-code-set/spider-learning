import scrapy
import urllib.parse as p
from ..items import WangzheItem

class WangzheImageSpider(scrapy.Spider):
    name = 'WangZhe_Image'
    allowed_domains = ['apps.game.qq.com']
    start_urls = [f'https://apps.game.qq.com/cgi-bin/ams/module/ishow/V1.0/query/workList_inc.cgi?activityId=2735&sVerifyCode=ABCD&sDataType=JSON&iListNum=20&totalpage=0&page={page}&iOrder=0&iSortNumClose=1&iAMSActivityId=51991&_everyRead=true&iTypeId=2&iFlowId=267733&iActId=2735&iModuleId=2735&_=1665300551043' for page in range(0, 5)]

    def parse(self, response):
        item = WangzheItem()
        url_list = []
        title_list = []
        for i in response.json()['List']:
            for j in range(2, 9):
                url_list.append(p.unquote(i[f'sProdImgNo_{j}']).replace('200', '0'))
                title_list.append(p.unquote(i[f'sProdImgNo_{j}']).replace('200', '0').split('/')[-2])
        item['image_urls'] = url_list
        item['title'] = title_list
        yield item