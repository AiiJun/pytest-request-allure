import pytest
from baseAPi.base_api import BaseAPI
from config import *


@pytest.fixture(scope="session")
def get_token():
    # 实例化一个接口请求对象
    my_api = BaseAPI()
    # 调用封装好的获取token的方法，获取token，token存储在对象my_api的token属性中
    my_api.my_get_token(url=token_url,corpid=corpid,corpsecret=corpsecret)
    return my_api