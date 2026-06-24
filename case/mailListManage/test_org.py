import pytest
from baseTools.my_logger import my_logger
from baseTools.read_yaml import my_read_yaml
from main import obj_path
import os
import allure

key_word = 'create_org'
create_org_datas = my_read_yaml(os.path.join(obj_path, "caseData\mailListManage\org_manage.yaml"), key_word)

@allure.epic("通讯录管理")
@allure.feature("部门管理")
@allure.story("创建部门")
class Test_Org():
    @pytest.mark.parametrize("title,  case_data", [(data.get("title"), data) for data in create_org_datas])
    def test_create_org(self, get_token, case_data, title):
        
        # 动态allure信息（运行时读取每条用例数据）
        allure.dynamic.title(title)
        allure.dynamic.severity(case_data["type"])

        # 获取token,前置中已经成功获取token，token是my_api对象里的token属性
        my_logger.info("开始执行测试用例: {}".format(case_data["title"]))
        my_api = get_token
        #准备测试数据
        json_data = case_data.get("json_data")
        # 请求接口
        my_api.my_request(method=case_data["method"],url=case_data["url"],json=json_data)
        # 断言响应
        assert case_data["expect"] == my_api.response.json()["errcode"]