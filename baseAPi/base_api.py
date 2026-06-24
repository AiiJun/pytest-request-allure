import requests
from baseTools.my_logger import my_logger
import logging

class BaseAPI():

    def my_request(self, method, url, **kwargs):
        """
        企业微信接口请求的封装
        """
        my_logger.info(f"开始请求接口：{url},请求方式：{method},请求参数：{kwargs}")
        try:
            # 判断token是否存在，如果存在直接封装请求参数使用
            if hasattr(self, "token"):
                self.response = requests.request(method=method, url=url, params={"access_token":self.token}, **kwargs)
            else:
                self.response = requests.request(method=method, url=url, **kwargs)
            my_logger.info("接口请求成功，响应信息为：{}".format(self.response.text))
        except:
            my_logger.warning("接口请求失败，请检查请求信息")
            raise "接口请求失败"
        
    def my_get_token(self, url, corpid, corpsecret):
        my_params = {
            "corpid": corpid,
            "corpsecret": corpsecret
        }
        my_logger.info("请求接口，获取token————")
        self.my_request(method="get",url=url,params=my_params)
        try:
            self.token = self.response.json()["access_token"]
            logging.info("token获取成功，值为：{}".format(self.token))
        except:
            logging.info("token获取失败，请检查报错信息：{}".format(self.response.text))
            raise
# api = BaseAPI()
# api.my_get_token(url="https://qyapi.weixin.qq.com/cgi-bin/gettoken",
#                 corpid="ww323328f55777b443",
#                 corpsecret="4Ii3uwUSjGntizkQVDWoteLwwv_SXS1O4g3G3FmxdDk")